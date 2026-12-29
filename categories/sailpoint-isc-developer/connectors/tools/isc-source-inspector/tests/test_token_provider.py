import os
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from token_provider import TokenProvider, secret


class TokenProviderTests(unittest.TestCase):
    def test_fetch_and_cache_short_lived_token(self):
        response = MagicMock(status_code=200)
        response.json.return_value = {'access_token': 'test-access-token', 'expires_in': 120}
        client = MagicMock()
        client.post.return_value = response
        context = MagicMock()
        context.__enter__.return_value = client
        with patch.dict(os.environ, {'SAILPOINT_CLIENT_ID': 'test-id', 'SAILPOINT_CLIENT_SECRET': 'test-secret'}, clear=True), patch('token_provider.httpx.Client', return_value=context):
            provider = TokenProvider()
            self.assertEqual(provider.get('https://example.api.identitynow.com'), 'test-access-token')
            self.assertEqual(provider.get('https://example.api.identitynow.com'), 'test-access-token')
        client.post.assert_called_once()
        self.assertEqual(client.post.call_args.args[0], 'https://example.api.identitynow.com/oauth/token')
        self.assertEqual(client.post.call_args.kwargs['data']['grant_type'], 'client_credentials')

    def test_error_does_not_expose_response_or_credentials(self):
        response = MagicMock(status_code=401, text='test-secret')
        client = MagicMock()
        client.post.return_value = response
        context = MagicMock()
        context.__enter__.return_value = client
        with patch.dict(os.environ, {'SAILPOINT_CLIENT_ID': 'test-id', 'SAILPOINT_CLIENT_SECRET': 'test-secret'}, clear=True), patch('token_provider.httpx.Client', return_value=context):
            with self.assertRaises(ValueError) as raised:
                TokenProvider().get('https://example.api.identitynow.com')
            self.assertNotIn('test-secret', str(raised.exception))

    def test_mounted_secret_and_ambiguous_configuration(self):
        with tempfile.NamedTemporaryFile(mode='w') as file:
            file.write('file-secret\n')
            file.flush()
            with patch.dict(os.environ, {'SAILPOINT_CLIENT_SECRET_FILE': file.name}, clear=True):
                self.assertEqual(secret('SAILPOINT_CLIENT_SECRET'), 'file-secret')
            with patch.dict(os.environ, {'SAILPOINT_CLIENT_SECRET_FILE': file.name, 'SAILPOINT_CLIENT_SECRET': 'also-set'}, clear=True), self.assertRaises(ValueError):
                secret('SAILPOINT_CLIENT_SECRET')

    def test_invalid_expiry_is_rejected(self):
        response = MagicMock(status_code=200)
        response.json.return_value = {'access_token': 'token', 'expires_in': -1}
        client = MagicMock()
        client.post.return_value = response
        context = MagicMock()
        context.__enter__.return_value = client
        with patch.dict(os.environ, {'SAILPOINT_CLIENT_ID': 'id', 'SAILPOINT_CLIENT_SECRET': 'secret'}, clear=True), patch('token_provider.httpx.Client', return_value=context), self.assertRaises(ValueError):
            TokenProvider().get('https://example.api.identitynow.com')


if __name__ == '__main__':
    unittest.main()
