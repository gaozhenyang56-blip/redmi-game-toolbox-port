import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'server' / 'github'))
from ssh_common import connection, remote_json

root = Path(__file__).parent
with connection() as client:
    remote_json(client, "from pathlib import Path;import json;p=Path('/opt/wonderlab-update-stage');p.mkdir(mode=0o700,exist_ok=True);(p/'static').mkdir(mode=0o700,exist_ok=True);print(json.dumps({'ok':True}))")
    with client.open_sftp() as sftp:
        for name in ('server.py', 'static/index.html', 'static/app.js', 'static/style.css'):
            sftp.put(str(root / name), '/opt/wonderlab-update-stage/' + name)
    result = remote_json(client, (root / 'install_remote.py').read_text(), timeout=180)
    assert result.get('ok'), 'Deployment failed'
    print(json.dumps(result))

def public_request(path):
    return urllib.request.Request('https://gaozy.tech/panel/wonderlab/' + path,
                                  headers={'User-Agent': 'WonderLab/1.4.0'})

with urllib.request.urlopen(public_request('api/v1/health'), timeout=20) as response:
    assert json.load(response)['service'] == 'wonderlab-updates'
with urllib.request.urlopen(public_request('api/v1/public-key'), timeout=20) as response:
    import hashlib
    public = json.load(response)['publicKey']
    assert hashlib.sha256(public.encode()).hexdigest() == result['publicKeySha256']
    print('Public HTTPS entry and signing key verified.')
