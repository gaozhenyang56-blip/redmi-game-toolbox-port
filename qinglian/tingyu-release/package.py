"""Package a Tingyu checkout for the existing server release key."""
import base64
import hashlib
import io
import json
import re
import secrets
import subprocess
import sys
import tarfile
from pathlib import Path

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main(source):
    source = source.resolve()
    target = Path(__file__).resolve().parent
    metadata = source / "artifacts/android-update.json"
    manifest = json.loads(metadata.read_text())
    apk = source / "artifacts" / f"tingyu-{manifest['versionName']}.apk"
    digest = lambda data: hashlib.sha256(data).hexdigest()
    if digest(apk.read_bytes()) != manifest["sha256"]:
        raise ValueError("APK checksum mismatch")

    tracked = subprocess.check_output(["git", "-C", str(source), "ls-files", "-z", "web/"]).decode().split("\0")
    web_files = [Path(path) for path in tracked if path and not path.endswith("/README.md")]
    files = [(source / path, path.relative_to("web")) for path in web_files]
    files.extend((path, path.relative_to(source)) for path in (metadata, apk))
    preview_meta = source / "artifacts/android-preview.json"
    if preview_meta.is_file():
        preview = json.loads(preview_meta.read_text())
        version = preview["versionName"]
        if not isinstance(version,str) or not re.fullmatch(r"[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}", version):
            raise ValueError("Invalid Android preview version")
        preview_apk = source / "artifacts" / f"tingyu-{version}.apk"
        if digest(preview_apk.read_bytes()) != preview["sha256"]:
            raise ValueError("Preview APK checksum mismatch")
        files.extend((path, path.relative_to(source)) for path in (preview_meta, preview_apk))
    data = io.BytesIO()
    with tarfile.open(fileobj=data, mode="w:gz") as archive:
        for path, name in files:
            if not path.is_file() or path.is_symlink():
                raise ValueError(f"Invalid release file: {name}")
            archive.add(path, arcname=str(name), recursive=False)
    payload = data.getvalue()

    public_key = serialization.load_pem_public_key((target.parent / "music-deploy/server-public.pem").read_bytes())
    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)
    ciphertext = AESGCM(key).encrypt(nonce, payload, b"Tingyu deployment v1")
    encrypted_key = public_key.encrypt(key, padding.OAEP(
        mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    (target / "release-payload.enc").write_bytes(ciphertext)
    (target / "release-envelope.json").write_text(json.dumps({
        "sha256": digest(payload),
        "cipherSha256": digest(ciphertext),
        "key": base64.b64encode(encrypted_key).decode(),
        "nonce": base64.b64encode(nonce).decode(),
    }, indent=2) + "\n")
    print(f"Encrypted Tingyu {manifest['versionName']} release with {len(files)} files")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
