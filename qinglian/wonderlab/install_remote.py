"""Executed only through the repository's pinned SSH deployment connection."""
import hashlib
import http.client
import json
import os
import pwd
import shutil
import ssl
import subprocess
import tempfile
import time
from pathlib import Path

BASE = Path('/opt/server-hub')
STAGE = Path('/opt/wonderlab-update-stage')
DATA = Path('/var/lib/server-hub/wonderlab')
DROPIN = Path('/etc/systemd/system/server-hub.service.d/wonderlab.conf')


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True, timeout=40).stdout.strip()


def health(path, expected):
    connection = http.client.HTTPConnection('127.0.0.1', 9178, timeout=10)
    connection.request('GET', path, headers={'Host': 'gaozy.tech'})
    response = connection.getresponse()
    body = response.read()
    connection.close()
    assert response.status == expected, (path, response.status)
    return body


app = BASE / 'app.py'
before = app.read_text()
unit_before = {name: run('systemctl', 'show', name, '--property=MainPID,ActiveEnterTimestampMonotonic')
               for name in ('x-ui', 'qinglian-hy2', 'astrbot', 'napcat-login')}
backup = Path(tempfile.mkdtemp(prefix='wonderlab-before-', dir='/root'))
backup.chmod(0o700)
shutil.copy2(app, backup / 'app.py')
module = BASE / 'wonderlab.py'
had_module = module.exists()
if had_module:
    shutil.copy2(module, backup / 'wonderlab.py')
had_dropin = DROPIN.exists()
if had_dropin:
    shutil.copy2(DROPIN, backup / 'wonderlab.conf')
had_static = (BASE / 'wonderlab-static').exists()
if had_static:
    shutil.copytree(BASE / 'wonderlab-static', backup / 'wonderlab-static')

try:
    user = pwd.getpwnam('server-hub')
    DATA.mkdir(mode=0o750, exist_ok=True)
    os.chown(DATA, user.pw_uid, user.pw_gid)
    for name in ('uploads', 'packages', 'releases'):
        directory = DATA / name
        directory.mkdir(mode=0o750, exist_ok=True)
        os.chown(directory, user.pw_uid, user.pw_gid)
    key = DATA / 'signing.key'
    if not key.exists():
        run('openssl', 'genpkey', '-algorithm', 'RSA', '-pkeyopt', 'rsa_keygen_bits:3072', '-out', str(key))
    key.chmod(0o600)
    os.chown(key, user.pw_uid, user.pw_gid)
    public = DATA / 'signing.pub'
    run('openssl', 'pkey', '-in', str(key), '-pubout', '-out', str(public))
    public.chmod(0o644)
    for name in ('index.html', 'app.js', 'style.css'):
        destination = BASE / 'wonderlab-static' / name
        destination.parent.mkdir(mode=0o755, exist_ok=True)
        shutil.copyfile(STAGE / 'static' / name, destination)
        destination.chmod(0o644)
    shutil.copyfile(STAGE / 'server.py', module)
    module.chmod(0o644)

    patched = before
    if 'import wonderlab' not in patched:
        patched = 'import wonderlab\n' + patched
    get_marker = ' def do_GET(self):\n'
    post_marker = ' def do_POST(self):\n'
    if 'return wonderlab.handle_get(self)' not in patched:
        assert patched.count(get_marker) == 1
        patched = patched.replace(get_marker, get_marker +
            "  if self.route().startswith('/wonderlab/'):return wonderlab.handle_get(self)\n")
    if 'return wonderlab.handle_post(self)' not in patched:
        assert patched.count(post_marker) == 1
        patched = patched.replace(post_marker, post_marker +
            "  if self.route().startswith('/wonderlab/'):return wonderlab.handle_post(self)\n")
    compile(patched, str(app), 'exec')
    compile(module.read_text(), str(module), 'exec')
    temporary = app.with_name('app.py.wonderlab-new')
    temporary.write_text(patched)
    temporary.chmod(0o644)
    os.replace(temporary, app)
    DROPIN.parent.mkdir(mode=0o755, exist_ok=True)
    DROPIN.write_text('[Service]\nReadWritePaths=/var/lib/server-hub/wonderlab\n')
    run('systemctl', 'daemon-reload')
    run('systemctl', 'restart', 'server-hub')
    for attempt in range(20):
        try:
            assert json.loads(health('/panel/wonderlab/api/v1/health', 200))['service'] == 'wonderlab-updates'
            break
        except Exception:
            if attempt == 19:
                raise
            time.sleep(1)
    health('/panel/wonderlab/admin/state', 401)
    health('/panel/wonderlab/', 200)
    health('/panel/health', 200)
    if not (DATA / 'active.json').exists():
        health('/panel/wonderlab/api/v1/latest', 204)
    private = json.loads(Path('/opt/astrbot/data/config/astrbot_plugin_baidu_curl_config.json').read_text(encoding='utf-8-sig'))
    def api(method, path, body=None, cookie=None, origin='https://gaozy.tech'):
        connection = http.client.HTTPConnection('127.0.0.1', 9178, timeout=15)
        headers = {'Host': 'gaozy.tech', 'Origin': origin, 'Content-Type': 'application/json'}
        if cookie:
            headers['Cookie'] = cookie
        connection.request(method, path, body=json.dumps(body).encode() if body is not None else None, headers=headers)
        response = connection.getresponse()
        value = (response.status, dict(response.getheaders()), response.read())
        connection.close()
        return value
    code, headers, _ = api('POST', '/panel/api/login', {'username': private['openlist_user'], 'password': private['openlist_pass']})
    assert code == 200
    cookie = headers['Set-Cookie'].split(';')[0]
    assert api('GET', '/panel/wonderlab/admin/state', cookie=cookie)[0] == 200
    assert api('POST', '/panel/wonderlab/admin/uploads', {}, cookie, 'https://example.org')[0] == 403
    code, _, body = api('POST', '/panel/wonderlab/admin/uploads',
                        {'version': '1.4.1', 'build': 2026112903, 'notes': 'deployment-check', 'size': 32}, cookie)
    assert code == 201
    upload_id = json.loads(body)['id']
    for extension in ('.json', '.part'):
        (DATA / 'uploads' / (upload_id + extension)).unlink()
    assert all(run('systemctl', 'show', name, '--property=MainPID,ActiveEnterTimestampMonotonic') == old
               for name, old in unit_before.items())
    print(json.dumps({'ok': True, 'authenticated_panel_verified': True, 'empty_feed_verified': True,
                      'url': 'https://gaozy.tech/panel/wonderlab/',
                      'publicKeySha256': hashlib.sha256(public.read_bytes()).hexdigest(), 'backup': str(backup)}))
except Exception:
    shutil.copy2(backup / 'app.py', app)
    if had_module:
        shutil.copy2(backup / 'wonderlab.py', module)
    elif module.exists():
        module.unlink()
    if had_dropin:
        shutil.copy2(backup / 'wonderlab.conf', DROPIN)
    else:
        DROPIN.unlink(missing_ok=True)
    if had_static:
        shutil.copytree(backup / 'wonderlab-static', BASE / 'wonderlab-static', dirs_exist_ok=True)
    run('systemctl', 'daemon-reload')
    run('systemctl', 'restart', 'server-hub')
    raise
