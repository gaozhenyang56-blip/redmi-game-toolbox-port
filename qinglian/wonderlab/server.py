"""WonderLab releases, mounted below the existing authenticated service hub."""
import base64
import hashlib
import json
import os
import re
import secrets
import subprocess
import threading
import time
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

DATA = Path('/var/lib/server-hub/wonderlab')
STATIC = Path(__file__).parent / 'wonderlab-static'
PREFIX = '/panel/wonderlab'
PUBLIC = 'https://gaozy.tech' + PREFIX
LIMIT = 512 * 1024 * 1024
CHUNK = 4 * 1024 * 1024
LOCK = threading.Lock()


def digest(path):
    value = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            value.update(chunk)
    return value.hexdigest()


def atomic_json(path, value):
    temporary = path.with_name(path.name + '.new')
    temporary.write_text(json.dumps(value, ensure_ascii=False), encoding='utf-8')
    os.replace(temporary, path)


def json_body(handler):
    length = int(handler.headers.get('Content-Length', '0'))
    if not 0 < length <= 20000:
        raise ValueError('请求过大')
    raw = handler.rfile.read(length)
    if len(raw) != length:
        raise ValueError('请求未完整接收')
    return json.loads(raw)


def metadata(value):
    version = str(value.get('version', '')).strip()
    notes = str(value.get('notes', '')).strip()
    build = value.get('build')
    size = value.get('size')
    if not re.fullmatch(r'[0-9][0-9A-Za-z.+_-]{0,39}', version):
        raise ValueError('版本号格式无效')
    if type(build) is not int or not 2026112901 < build < 9007199254740991:
        raise ValueError('构建号应大于 2026112901')
    if type(size) is not int or not 16 <= size <= LIMIT:
        raise ValueError('更新包最大 512 MiB')
    if not 1 <= len(notes) <= 8000:
        raise ValueError('请填写更新日志，最多 8000 字')
    return {'version': version, 'build': build, 'notes': notes, 'size': size}


def sign_manifest(release):
    raw = json.dumps(release, ensure_ascii=False, separators=(',', ':')).encode()
    signature = subprocess.run(
        ['openssl', 'dgst', '-sha256', '-sign', str(DATA / 'signing.key')],
        input=raw, check=True, capture_output=True, timeout=15).stdout
    return {'payload': base64.b64encode(raw).decode(),
            'signature': base64.b64encode(signature).decode()}


def route(handler):
    return urlsplit(handler.path).path.removeprefix('/panel').removeprefix('/wonderlab')


def handle_get(handler):
    path = route(handler)
    if path == '/api/v1/health':
        return handler.reply(200, {'ok': True, 'service': 'wonderlab-updates', 'schema': 1})
    if path == '/api/v1/public-key':
        return handler.reply(200, {'publicKey': (DATA / 'signing.pub').read_text()})
    if path == '/api/v1/latest':
        active = DATA / 'active.json'
        if not active.exists():
            return handler.reply(204, b'', 'application/json; charset=utf-8')
        return handler.reply(200, json.loads(active.read_text()))
    match = re.fullmatch(r'/packages/([0-9a-f]{64})\.asar', path)
    if match:
        file = DATA / 'packages' / (match[1] + '.asar')
        if not file.is_file():
            return handler.reply(404, {'error': '更新包不存在'})
        handler.send_response(200)
        handler.send_header('Content-Type', 'application/octet-stream')
        handler.send_header('Content-Length', str(file.stat().st_size))
        handler.send_header('X-Content-Type-Options', 'nosniff')
        handler.send_header('Cache-Control', 'public, max-age=31536000, immutable')
        handler.end_headers()
        try:
            with file.open('rb') as source:
                for part in iter(lambda: source.read(256 * 1024), b''):
                    handler.wfile.write(part)
        except (BrokenPipeError, ConnectionResetError):
            pass
        return
    if not handler.auth():
        if path in ('/', '/app.js', '/style.css'):
            return handler.reply(200, (STATIC / ('index.html' if path == '/' else path[1:])).read_bytes(),
                                 {'/': 'text/html; charset=utf-8', '/app.js': 'text/javascript; charset=utf-8',
                                  '/style.css': 'text/css; charset=utf-8'}[path])
        return handler.reply(401, {'error': '请先在服务聚合面板登录'})
    if path in ('/', '/app.js', '/style.css'):
        return handler.reply(200, (STATIC / ('index.html' if path == '/' else path[1:])).read_bytes(),
                             {'/': 'text/html; charset=utf-8', '/app.js': 'text/javascript; charset=utf-8',
                              '/style.css': 'text/css; charset=utf-8'}[path])
    if path == '/admin/state':
        files = sorted((DATA / 'releases').glob('*.json'), key=lambda p: p.stat().st_mtime, reverse=True)
        releases = [json.loads(p.read_text()) for p in files[:20]]
        return handler.reply(200, {'releases': releases, 'api': PUBLIC + '/api/v1/latest'})
    return handler.reply(404, {'error': '页面不存在'})


def handle_post(handler):
    if not handler.auth():
        return handler.reply(401, {'error': '请先在服务聚合面板登录'})
    # Only the known HTTPS management origin may mutate releases.
    if handler.headers.get('Origin') != 'https://gaozy.tech':
        return handler.reply(403, {'error': '请求来源不匹配'})
    path = route(handler)
    try:
        with LOCK:
            if path == '/admin/uploads':
                info = metadata(json_body(handler))
                token = secrets.token_hex(20)
                info['createdAt'] = int(time.time())
                atomic_json(DATA / 'uploads' / (token + '.json'), info)
                (DATA / 'uploads' / (token + '.part')).touch()
                return handler.reply(201, {'id': token, 'chunkSize': CHUNK})
            match = re.fullmatch(r'/admin/uploads/([0-9a-f]{40})/(chunk|publish)', path)
            if not match:
                return handler.reply(404, {'error': '接口不存在'})
            token, action = match.groups()
            info_path = DATA / 'uploads' / (token + '.json')
            info = json.loads(info_path.read_text())
            file = DATA / 'uploads' / (token + '.part')
            if time.time() - info['createdAt'] > 86400:
                raise ValueError('上传会话已过期')
            if action == 'chunk':
                length = int(handler.headers.get('Content-Length', '0'))
                offset = int(parse_qs(urlsplit(handler.path).query).get('offset', ['-1'])[0])
                if not 0 < length <= CHUNK or offset < 0 or offset + length > info['size']:
                    raise ValueError('分块范围无效')
                block = handler.rfile.read(length)
                if len(block) != length:
                    raise ValueError('分块未完整接收')
                current = file.stat().st_size
                if offset < current:
                    with file.open('rb') as stream:
                        stream.seek(offset)
                        if stream.read(length) != block:
                            raise ValueError('重试分块内容不一致')
                elif offset == current:
                    with file.open('ab') as stream:
                        stream.write(block)
                else:
                    return handler.reply(409, {'error': '上传顺序错误', 'offset': current})
                return handler.reply(200, {'offset': file.stat().st_size})
            if file.stat().st_size != info['size']:
                raise ValueError('更新包尚未完整上传')
            with file.open('rb') as stream:
                header = stream.read(16)
            if int.from_bytes(header[:4], 'little') != 4:
                raise ValueError('请选择 app.asar 更新包')
            active = DATA / 'active.json'
            if active.exists():
                old = json.loads(base64.b64decode(json.loads(active.read_text())['payload']))
                if info['build'] <= old['build']:
                    raise ValueError('构建号必须大于已发布版本')
            sha = digest(file)
            release = dict(info, schema=1, app='wonderlab', platform='win32-ia32', minLauncher=2,
                           sha256=sha, url=PUBLIC + '/packages/' + sha + '.asar', publishedAt=int(time.time()))
            envelope = sign_manifest(release)
            package = DATA / 'packages' / (sha + '.asar')
            if not package.exists():
                os.replace(file, package)
            atomic_json(DATA / 'releases' / (str(info['build']) + '.json'), release)
            atomic_json(active, envelope)
            info_path.unlink(missing_ok=True)
            file.unlink(missing_ok=True)
            return handler.reply(200, {'ok': True, 'release': release})
    except (ValueError, KeyError, FileNotFoundError, json.JSONDecodeError):
        return handler.reply(400, {'error': '请求无效，请检查版本、构建号、日志和更新包'})
    except (OSError, subprocess.SubprocessError):
        return handler.reply(503, {'error': '发布失败，请稍后重试'})
