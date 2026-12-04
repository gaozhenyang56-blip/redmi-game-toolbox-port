import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path("qinglian/server/github").resolve()))
from ssh_common import connection, remote_json

REMOTE = r"""
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
import time
from urllib.request import urlopen

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

transfer = Path('/var/lib/tingyu-deploy')
envelope = json.loads((transfer / 'release-envelope.json').read_text())
ciphertext = (transfer / 'release-payload.enc').read_bytes()
digest = lambda data: hashlib.sha256(data).hexdigest()
if digest(ciphertext) != envelope['cipherSha256']:
    raise ValueError('Ciphertext checksum mismatch')
private_key = serialization.load_pem_private_key((transfer / 'transfer.pem').read_bytes(), password=None)
key = private_key.decrypt(base64.b64decode(envelope['key']), padding.OAEP(
    mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
payload = AESGCM(key).decrypt(base64.b64decode(envelope['nonce']), ciphertext, b'Tingyu deployment v1')
release_hash = digest(payload)
if release_hash != envelope['sha256']:
    raise ValueError('Payload checksum mismatch')

app = Path('/opt/tingyu')
current = app / 'current'
previous = current.resolve(strict=True)
releases = app / 'releases'
release = releases / release_hash[:16]
node = app / 'node' / 'node'
if not release.exists():
    stage = Path(tempfile.mkdtemp(prefix='staging-', dir=releases))
    try:
        with tarfile.open(fileobj=io.BytesIO(payload), mode='r:gz') as archive:
            for member in archive:
                destination = (stage / member.name).resolve()
                if not destination.is_relative_to(stage) or not member.isfile():
                    raise ValueError('Invalid release entry')
                destination.parent.mkdir(parents=True, exist_ok=True)
                with archive.extractfile(member) as source, destination.open('xb') as target:
                    shutil.copyfileobj(source, target)
        for item in stage.rglob('*'):
            item.chmod(0o755 if item.is_dir() else 0o644)
        stage.chmod(0o755)
        subprocess.run([str(node), '--check', str(stage / 'server.cjs')], check=True, capture_output=True)
        stage.rename(release)
    finally:
        if stage.exists():
            shutil.rmtree(stage)

def activate(target):
    temporary = app / 'current.next'
    temporary.unlink(missing_ok=True)
    temporary.symlink_to(target)
    os.replace(temporary, current)
    subprocess.run(['systemctl', 'restart', 'tingyu-music'], check=True, capture_output=True)

account_storage = (release / 'accounts.cjs').is_file()
dropin = Path('/etc/systemd/system/tingyu-music.service.d/accounts.conf')
dropin_before = dropin.read_bytes() if dropin.exists() else None
storage_changed = False
if account_storage and dropin_before != b'[Service]\nStateDirectory=tingyu-music\nStateDirectoryMode=0700\n':
    dropin.parent.mkdir(parents=True, exist_ok=True)
    dropin.write_bytes(b'[Service]\nStateDirectory=tingyu-music\nStateDirectoryMode=0700\n')
    os.chmod(dropin, 0o644)
    storage_changed = True

base = 'http://127.0.0.1:9186/music'
try:
    if storage_changed:
        subprocess.run(['systemctl', 'daemon-reload'], check=True, capture_output=True)
    activate(release)
    for attempt in range(20):
        try:
            with urlopen(base + '/api/health', timeout=3) as response:
                health = json.load(response)
            with urlopen(base + '/api/update', timeout=3) as response:
                manifest = json.load(response)
            if not health['ok'] or health['version'] != manifest['versionName']:
                raise ValueError('Unexpected version')
            if account_storage:
                with urlopen(base + '/api/account/health', timeout=3) as response:
                    if not json.load(response)['ok']:
                        raise ValueError('Account storage unavailable')
            with urlopen('http://127.0.0.1:9186' + manifest['apkPath'], timeout=10) as response:
                if digest(response.read()) != manifest['sha256']:
                    raise ValueError('Served APK checksum mismatch')
            preview = release / 'artifacts/android-preview.json'
            if preview.is_file():
                info = json.loads(preview.read_text())
                with urlopen(base + '/download/android/preview.apk', timeout=10) as response:
                    if digest(response.read()) != info['sha256']:
                        raise ValueError('Served preview APK checksum mismatch')
            break
        except Exception:
            if attempt == 19:
                raise
            time.sleep(0.5)
except Exception:
    if storage_changed:
        if dropin_before is None:
            dropin.unlink(missing_ok=True)
        else:
            dropin.write_bytes(dropin_before)
        subprocess.run(['systemctl', 'daemon-reload'], check=True, capture_output=True)
    activate(previous)
    raise

print(json.dumps({'deployed': True, 'version': manifest['versionName'], 'release': release_hash[:16]}))
"""

if __name__ == "__main__":
    local = Path(__file__).resolve().parent
    remote = "/var/lib/tingyu-deploy"
    wrapped = "try:\n" + "".join(" " + line + "\n" for line in REMOTE.splitlines()) + (
        "except Exception as error:\n"
        " print(json.dumps({'deployed': False, 'errorType': type(error).__name__}))\n"
    )
    with connection() as client:
        with client.open_sftp() as sftp:
            for filename in ("release-envelope.json", "release-payload.enc"):
                temporary = f"{remote}/{filename}.next"
                sftp.put(str(local / filename), temporary)
                sftp.chmod(temporary, 0o600)
                sftp.posix_rename(temporary, f"{remote}/{filename}")
        result = remote_json(client, wrapped, timeout=180)
    print(json.dumps(result))
    if not result.get("deployed"):
        sys.exit(1)
