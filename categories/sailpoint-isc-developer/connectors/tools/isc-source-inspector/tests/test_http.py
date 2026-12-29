import os
import pathlib
import sys
import unittest

from starlette.testclient import TestClient

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from http_server import BearerGate, create_app

TOKEN = 'x' * 40


class HttpAuthTests(unittest.TestCase):
    def test_rejects_weak_token(self):
        with self.assertRaises(ValueError):
            BearerGate(None, 'short')

    def test_auth_gate_and_mcp_initialize(self):
        with TestClient(create_app(TOKEN), base_url='http://127.0.0.1:8000') as client:
            payload = {'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'test','version':'1'}}}
            headers = {'accept':'application/json, text/event-stream'}
            self.assertEqual(client.post('/mcp', json=payload, headers=headers).status_code, 401)
            self.assertEqual(client.post('/mcp', json=payload, headers={**headers,'Authorization':'Bearer '+ 'y'*40}).status_code, 401)
            response = client.post('/mcp', json=payload, headers={**headers,'Authorization':'Bearer '+TOKEN})
            self.assertEqual(response.status_code, 200)
            self.assertIn('serverInfo', response.text)


if __name__ == '__main__':
    unittest.main()
