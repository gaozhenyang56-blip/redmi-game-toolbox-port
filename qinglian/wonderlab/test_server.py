import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location('wonderlab', Path(__file__).with_name('server.py'))
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class Request:
    def __init__(self, path, authenticated=False, origin=None, body=b''):
        import io
        self.path = path
        self.authenticated = authenticated
        self.headers = {'Content-Length': str(len(body))}
        if origin:
            self.headers['Origin'] = origin
        self.rfile = io.BytesIO(body)
        self.result = None

    def auth(self):
        return self.authenticated

    def reply(self, status, body, content_type='application/json'):
        if content_type == 'application/json':
            json.dumps(body)
        self.result = status, body
        return self.result


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.old = module.DATA
        module.DATA = Path(self.directory.name)
        for name in ('uploads', 'packages', 'releases'):
            (module.DATA / name).mkdir()

    def tearDown(self):
        module.DATA = self.old
        self.directory.cleanup()

    def test_empty_feed_is_quiet(self):
        request = Request('/panel/wonderlab/api/v1/latest')
        module.handle_get(request)
        self.assertEqual(request.result[0], 204)

    def test_management_requires_session(self):
        request = Request('/panel/wonderlab/admin/state')
        module.handle_get(request)
        self.assertEqual(request.result[0], 401)
        request = Request('/panel/wonderlab/admin/uploads', origin='https://gaozy.tech')
        module.handle_post(request)
        self.assertEqual(request.result[0], 401)

    def test_mutation_requires_same_origin(self):
        request = Request('/panel/wonderlab/admin/uploads', authenticated=True, origin='https://example.org')
        module.handle_post(request)
        self.assertEqual(request.result[0], 403)

    def test_log_required_and_build_monotonic(self):
        valid = {'version': '1.4.2', 'notes': '更新日志', 'size': 100, 'build': 2026112903}
        self.assertEqual(module.metadata(valid)['notes'], '更新日志')
        for key, value in [('notes', ''), ('build', 2026112902), ('size', module.LIMIT + 1)]:
            with self.assertRaises(ValueError):
                module.metadata(dict(valid, **{key: value}))

    def test_chunk_retry_is_idempotent(self):
        body = json.dumps({'version': '1.4.2', 'notes': '改进连接', 'size': 32, 'build': 2026112903}).encode()
        request = Request('/panel/wonderlab/admin/uploads', True, 'https://gaozy.tech', body)
        module.handle_post(request)
        token = request.result[1]['id']
        path = '/panel/wonderlab/admin/uploads/' + token + '/chunk?offset=0'
        for _ in range(2):
            request = Request(path, True, 'https://gaozy.tech', b'1234567890123456')
            module.handle_post(request)
            self.assertEqual(request.result, (200, {'offset': 16}))
        request = Request(path, True, 'https://gaozy.tech', b'changed contents')
        module.handle_post(request)
        self.assertEqual(request.result[0], 400)
        self.assertEqual((module.DATA / 'uploads' / (token + '.part')).stat().st_size, 16)

    def test_incomplete_upload_cannot_publish(self):
        body = json.dumps({'version': '1.4.2', 'notes': '改进连接', 'size': 32, 'build': 2026112903}).encode()
        request = Request('/panel/wonderlab/admin/uploads', True, 'https://gaozy.tech', body)
        module.handle_post(request)
        token = request.result[1]['id']
        request = Request('/panel/wonderlab/admin/uploads/' + token + '/publish', True, 'https://gaozy.tech', b'{}')
        module.handle_post(request)
        self.assertEqual(request.result[0], 400)
        self.assertFalse((module.DATA / 'active.json').exists())


if __name__ == '__main__':
    unittest.main()
