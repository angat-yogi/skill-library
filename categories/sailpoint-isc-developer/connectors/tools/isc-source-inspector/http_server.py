"""Loopback-only HTTP adapter for local MCP integration testing.

This is not a production hosting or multi-user authorization solution.
"""
from __future__ import annotations

import hmac
from typing import Any

import uvicorn
from starlette.responses import PlainTextResponse

from server import mcp
from token_provider import secret


class BearerGate:
    def __init__(self, app: Any, token: str):
        if len(token) < 32 or not token.isascii() or any(c.isspace() for c in token):
            raise ValueError("MCP_INSPECTOR_ACCESS_KEY must be an ASCII token of at least 32 characters without whitespace.")
        self.app = app
        self.token = token.encode("ascii")

    async def __call__(self, scope: dict, receive: Any, send: Any) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        headers = [value for key, value in scope.get("headers", []) if key.lower() == b"authorization"]
        if len(headers) != 1 or not headers[0].startswith(b"Bearer ") or not hmac.compare_digest(headers[0][7:], self.token):
            response = PlainTextResponse("Unauthorized", status_code=401, headers={"WWW-Authenticate": "Bearer"})
            await response(scope, receive, send)
            return
        await self.app(scope, receive, send)


def create_app(token: str) -> BearerGate:
    return BearerGate(mcp.streamable_http_app(), token)


if __name__ == "__main__":
    # Explicit loopback binding prevents accidental public exposure during local tests.
    uvicorn.run(create_app(secret("MCP_INSPECTOR_ACCESS_KEY")), host="127.0.0.1", port=8000, access_log=False)
