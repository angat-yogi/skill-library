import importlib.util
import os
import pathlib
import sys
import unittest
from unittest.mock import patch

FILE = pathlib.Path(__file__).resolve().parents[1] / 'server.py'
sys.path.insert(0, str(FILE.parent))
spec = importlib.util.spec_from_file_location('server', FILE)
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)


class SourceInspectorTests(unittest.TestCase):
    def test_summary_does_not_return_nested_secrets(self):
        with patch.object(server, 'fetch', return_value={'id': 'abc', 'name': 'HR', 'connectorAttributes': {'password': 'secret'}, 'owner': {'email': 'private'}}):
            self.assertEqual(server.get_source('abc'), {'id': 'abc', 'name': 'HR'})

    def test_schema_excludes_arbitrary_fields(self):
        with patch.object(server, 'fetch', return_value=[{'name': 'account', 'attributes': [{'name': 'uid', 'type': 'string', 'value': 'secret'}], 'password': 'secret'}]):
            self.assertEqual(server.list_source_schemas('abc'), {'schemas': [{'name': 'account', 'attributes': [{'name': 'uid', 'type': 'string'}]}]})

    def test_invalid_id_cannot_construct_arbitrary_path(self):
        for value in ('../x', 'a/b', 'a?x=1', ''):
            with self.subTest(value=value), self.assertRaises(ValueError):
                server.get_source(value)

    def test_rejects_untrusted_origin(self):
        for url in ('http://tenant.api.identitynow.com', 'https://tenant.api.identitynow.com.evil.com', 'https://tenant.api.identitynow.com/path', 'https://evil.com'):
            with self.subTest(url=url), patch.dict(os.environ, {'SAILPOINT_BASE_URL': url, 'SAILPOINT_ACCESS_TOKEN': 'x'}), self.assertRaises(ValueError):
                server.config()

    def test_bound_pagination(self):
        with self.assertRaises(ValueError):
            server.list_sources(limit=101)
        with patch.object(server, 'fetch', return_value=[{'id': '1'}]) as fetch:
            self.assertTrue(server.list_sources(limit=1)['more_may_exist'])
            fetch.assert_called_once_with('/sources/v1', {'limit': 1, 'offset': 0})

    def test_health_never_returns_connector_attributes(self):
        with patch.object(server, 'fetch', return_value={'id':'1','health':{'healthy':False,'status':'ERROR','token':'secret'},'connectorAttributes':{'password':'secret'}}):
            self.assertEqual(server.get_source_health('1'), {'id':'1','health':{'healthy':False,'status':'ERROR'}})


class HttpRequestTests(unittest.TestCase):
    def test_read_only_request_and_sensitive_output_filtering(self):
        import httpx
        received = []
        def handle(request):
            received.append(request)
            return httpx.Response(200, json={'id': 's1', 'name': 'Test', 'connectorAttributes': {'password': 'hidden'}})
        original_client = httpx.Client
        def client(**kwargs):
            return original_client(transport=httpx.MockTransport(handle), **kwargs)
        with patch.dict(os.environ, {'SAILPOINT_BASE_URL': 'https://example.api.identitynow.com', 'SAILPOINT_ACCESS_TOKEN': 'synthetic'}, clear=True), patch.object(server.httpx, 'Client', side_effect=client):
            self.assertEqual(server.get_source('s1'), {'id': 's1', 'name': 'Test'})
        self.assertEqual(received[0].method, 'GET')
        self.assertEqual(received[0].url.path, '/sources/v1/s1')
        self.assertEqual(received[0].headers['authorization'], 'Bearer synthetic')

    def test_rejects_oversized_response_and_does_not_follow_redirect(self):
        import httpx
        original_client = httpx.Client
        for response in (httpx.Response(200, content=b'x' * 2_000_001), httpx.Response(302, headers={'Location': 'https://evil.example/'})):
            def client(**kwargs):
                return original_client(transport=httpx.MockTransport(lambda request: response), **kwargs)
            with self.subTest(status=response.status_code), patch.dict(os.environ, {'SAILPOINT_BASE_URL': 'https://example.api.identitynow.com', 'SAILPOINT_ACCESS_TOKEN': 'synthetic'}, clear=True), patch.object(server.httpx, 'Client', side_effect=client), self.assertRaises(ValueError):
                server.get_source('s1')


if __name__ == '__main__':
    unittest.main()
