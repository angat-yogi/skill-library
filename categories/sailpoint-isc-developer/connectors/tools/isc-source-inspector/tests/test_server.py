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


if __name__ == '__main__':
    unittest.main()
