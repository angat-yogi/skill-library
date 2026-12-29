"""SailPoint client-credentials token acquisition; no secrets or tokens are logged."""
from __future__ import annotations

import os
import threading
import time
from pathlib import Path

import httpx


def secret(name: str) -> str:
    """Read a secret from the environment or a mounted file, never both."""
    value = os.getenv(name, "")
    filename = os.getenv(name + "_FILE", "")
    if value and filename:
        raise ValueError(f"Configure only one of {name} and {name}_FILE.")
    if filename:
        try:
            with Path(filename).open("rb") as stream:
                raw = stream.read(8193)
            if len(raw) > 8192:
                raise ValueError("Secret file is too large.")
            value = raw.decode("utf-8").strip()
        except (OSError, UnicodeError):
            raise ValueError(f"Unable to read {name}_FILE.") from None
    if not value or "\n" in value or "\r" in value:
        raise ValueError(f"Configure {name} securely in the hosting environment.")
    return value


class TokenProvider:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._token = ""
        self._expires = 0.0
        self._tenant = ""

    def get(self, base: str) -> str:
        with self._lock:
            if self._tenant == base and self._token and time.monotonic() < self._expires:
                return self._token
            client_id = secret("SAILPOINT_CLIENT_ID")
            client_secret = secret("SAILPOINT_CLIENT_SECRET")
            try:
                with httpx.Client(timeout=20.0, follow_redirects=False, trust_env=False) as client:
                    response = client.post(base + "/oauth/token", data={"grant_type": "client_credentials", "client_id": client_id, "client_secret": client_secret}, headers={"Accept": "application/json"})
                    if response.status_code != 200:
                        raise ValueError(f"SailPoint token request failed with HTTP {response.status_code}.")
                    result = response.json()
            except httpx.HTTPError:
                raise ValueError("SailPoint token request failed; check connectivity.") from None
            if not isinstance(result, dict) or not isinstance(result.get("access_token"), str) or not result["access_token"]:
                raise ValueError("SailPoint token response did not contain an access token.")
            expires = result.get("expires_in")
            if not isinstance(expires, (int, float)) or isinstance(expires, bool) or not 0 < expires <= 86400:
                raise ValueError("SailPoint token response contained an invalid or unsupported lifetime.")
            self._token = result["access_token"]
            self._tenant = base
            # Refresh before expiry, using at least half the lifetime for short-lived tokens.
            self._expires = time.monotonic() + max(0, expires - min(60, expires / 2))
            return self._token


provider = TokenProvider()
