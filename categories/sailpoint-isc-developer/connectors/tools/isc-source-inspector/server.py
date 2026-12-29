"""Read-only SailPoint ISC source inspection over MCP stdio."""
from __future__ import annotations

import json
import os
import re
from typing import Any
from urllib.parse import urlsplit

import httpx
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

from token_provider import provider, secret

mcp = FastMCP("SailPoint ISC Source Inspector")
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=True)
SOURCE_ID = re.compile(r"^[A-Za-z0-9_-]{1,128}$")
SOURCE_FIELDS = ("id", "name", "type", "connector", "connectorName", "connectionType", "authoritative", "healthy", "status", "created", "modified")
SCHEMA_FIELDS = ("id", "name", "objectType", "identityAttribute", "displayAttribute", "includePermissions")
ATTRIBUTE_FIELDS = ("name", "type", "description", "isMulti", "isEntitlement", "isGroup", "isRequired")


def select(data: dict[str, Any], keys: tuple[str, ...]) -> dict[str, Any]:
    return {key: data[key] for key in keys if key in data and isinstance(data[key], (str, bool, int, float, type(None)))}


def config() -> tuple[str, str]:
    base = os.getenv("SAILPOINT_BASE_URL", "").rstrip("/")
    parsed = urlsplit(base)
    host = (parsed.hostname or "").lower()
    if (parsed.scheme != "https" or not host.endswith(".api.identitynow.com")
            or host == "api.identitynow.com" or parsed.path or parsed.query or parsed.fragment
            or parsed.username or parsed.password or parsed.port not in (None, 443)):
        raise ValueError("Set SAILPOINT_BASE_URL to your HTTPS tenant API origin (tenant.api.identitynow.com).")
    if os.getenv("SAILPOINT_ACCESS_TOKEN") or os.getenv("SAILPOINT_ACCESS_TOKEN_FILE"):
        token = secret("SAILPOINT_ACCESS_TOKEN")
    else:
        token = provider.get(base)
    return base, token


def fetch(path: str, params: dict[str, Any] | None = None) -> Any:
    base, token = config()
    try:
        with httpx.Client(timeout=20.0, follow_redirects=False, trust_env=False) as client:
            with client.stream("GET", base + path, params=params, headers={"Authorization": f"Bearer {token}", "Accept": "application/json"}) as response:
                if response.status_code != 200:
                    raise ValueError(f"SailPoint returned HTTP {response.status_code}; verify permissions, endpoint availability, and rate limits.")
                content = bytearray()
                for chunk in response.iter_bytes():
                    content.extend(chunk)
                    if len(content) > 2_000_000:
                        raise ValueError("SailPoint response exceeded the 2 MB limit.")
                try:
                    return json.loads(content)
                except (ValueError, UnicodeDecodeError):
                    raise ValueError("SailPoint returned invalid JSON.") from None
    except (httpx.HTTPError, ValueError) as exc:
        if isinstance(exc, ValueError):
            raise
        raise ValueError("SailPoint request failed; check network connectivity and tenant URL.") from None


def source_id(value: str) -> str:
    if not SOURCE_ID.fullmatch(value):
        raise ValueError("Invalid source ID.")
    return value


@mcp.tool(annotations=READ_ONLY)
def list_sources(limit: int = 25, offset: int = 0) -> dict:
    """List a page of source summaries; excludes connector attributes and secrets."""
    if not 1 <= limit <= 100 or not 0 <= offset <= 10000:
        raise ValueError("limit must be 1–100 and offset must be 0–10000.")
    data = fetch("/sources/v1", {"limit": limit, "offset": offset})
    if not isinstance(data, list):
        raise ValueError("Unexpected SailPoint source list response.")
    return {"sources": [select(item, SOURCE_FIELDS) for item in data if isinstance(item, dict)], "limit": limit, "offset": offset, "more_may_exist": len(data) == limit}


@mcp.tool(annotations=READ_ONLY)
def get_source(source: str) -> dict:
    """Get a source's non-secret summary by source ID."""
    data = fetch(f"/sources/v1/{source_id(source)}")
    if not isinstance(data, dict):
        raise ValueError("Unexpected SailPoint source response.")
    return select(data, SOURCE_FIELDS)


@mcp.tool(annotations=READ_ONLY)
def get_source_health(source: str) -> dict:
    """Get source health status by source ID; does not run a connection test."""
    data = fetch(f"/sources/v1/{source_id(source)}/source-health")
    if not isinstance(data, dict):
        raise ValueError("Unexpected SailPoint source health response.")
    result = select(data, SOURCE_FIELDS + ("since",))
    if isinstance(data.get("health"), dict):
        result["health"] = select(data["health"], ("healthy", "status", "since"))
    return result


@mcp.tool(annotations=READ_ONLY)
def list_source_schemas(source: str) -> dict:
    """List source schema metadata and attribute names, excluding mapping expressions and values."""
    data = fetch(f"/sources/v1/{source_id(source)}/schemas")
    if not isinstance(data, list):
        raise ValueError("Unexpected SailPoint schema response.")
    schemas = []
    for item in data:
        if isinstance(item, dict):
            result = select(item, SCHEMA_FIELDS)
            if isinstance(item.get("attributes"), list):
                result["attributes"] = [select(a, ATTRIBUTE_FIELDS) for a in item["attributes"] if isinstance(a, dict)]
            schemas.append(result)
    return {"schemas": schemas}


if __name__ == "__main__":
    mcp.run(transport="stdio")
