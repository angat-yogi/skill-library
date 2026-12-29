# ISC Source Inspector (prototype)

A local stdio MCP server that reads SailPoint source summaries, source health, and schema metadata. It exposes only fixed GET operations; it does not run connection tests, aggregations, or provisioning. Connector attributes and arbitrary API responses are not returned. Source names, health, and schema metadata can still be sensitive; only connect trusted clients.

## Status

Prototype: validated using mocked responses, not a live tenant. The normal API origin must be `https://<tenant>.api.identitynow.com`; other regional or sovereign domains are not supported yet. Tenant authorization, API scopes, endpoint availability, and any plan restrictions must be verified against current SailPoint documentation before use. Some roles can read more than this server returns; use the least-privileged account and scopes your tenant supports. Source configuration details beyond the small allowlist are intentionally omitted.

## Run locally

Use Python 3.10 or later (see installed MCP SDK requirements) and install `requirements.txt` in an isolated environment. Configure `SAILPOINT_BASE_URL` with the tenant API origin and use the secret manager to supply `SAILPOINT_CLIENT_ID` and `SAILPOINT_CLIENT_SECRET` (or their corresponding `_FILE` variables for mounted secret files). The server exchanges them for an access token and refreshes its in-memory cache before expiry. As an alternative, `SAILPOINT_ACCESS_TOKEN` or `SAILPOINT_ACCESS_TOKEN_FILE` supplies a short-lived bearer token directly; do not configure both a variable and its `_FILE` form. Never commit or paste tokens into source or chat. Launch `python server.py` through an MCP client's stdio configuration. With a directly supplied access token, rotation and process restart are the operator’s responsibility. Client-credentials token acquisition has only been tested with synthetic responses; rotating client credentials may require a restart to discard the cached access token. No tenant is connected by installing it.

Do not expose this stdio server directly to the internet or deploy a shared HTTP wrapper without independently implemented authentication, authorization, encryption, tenant isolation, and secret handling. Hub source deployment and transport compatibility have not been validated. Review official docs and authorization before connecting.

## Local HTTP authentication test

`http_server.py` is a loopback-only development adapter. It requires `MCP_INSPECTOR_ACCESS_KEY` or `MCP_INSPECTOR_ACCESS_KEY_FILE` containing a randomly generated ASCII bearer key of at least 32 characters. Provide it through a local secret manager or client environment; do not commit it. Run `python http_server.py` and connect a compatible client to `http://127.0.0.1:8000/mcp` with `Authorization: Bearer <key>`. The server refuses missing or incorrect keys and remains bound to loopback. This key protects the local MCP endpoint; it is separate from the SailPoint access token. It is a single shared key, not OAuth, per-user access, or a hosted authorization system. HTTP traffic is unencrypted; do not proxy or expose this development adapter publicly.

Automated tests exercise the local bearer gate, MCP initialization, input validation, and output filtering using synthetic data. They do not validate a hosted deployment, real SailPoint credentials, permissions, or Hub compatibility. A tenant and a hosting provider's verified access controls and secret management are required before those can be tested.

See [SANDBOX-TEST.md](SANDBOX-TEST.md) for the planned tenant verification steps.

## MCP Market hosting status

Target: MCP Market Hub. The source is public, but Hub deployment, transport, per-user access controls, variable encryption, secret isolation, TLS termination, and token handling have not been verified for this server. The loopback HTTP adapter is not production hosting or an OAuth resource server. Do not expose it or place a tenant credential in Hub until these controls are established and tested. No tenant or Hub secret has been configured.

Before enabling real access: confirm the Hub deployment process and its supported transport; verify gateway authentication and authorization using an authenticated and an unauthenticated client; verify secrets are encrypted and never printed; configure a separate least-privileged SailPoint service principal and scopes permitted for source and schema reads; and test isolation and revocation. This prototype is single-tenant and holds a service credential; it does not provide per-user SailPoint authorization. Do not offer it as a multi-tenant service without designing and validating tenant isolation and delegated access.

## Official references

- [SailPoint authentication](https://developer.sailpoint.com/docs/api/authentication/)
- [Sources API](https://developer.sailpoint.com/docs/api/sources/)
- [Get source](https://developer.sailpoint.com/docs/api/get-source-v-1/)
- [Source health](https://developer.sailpoint.com/docs/api/get-source-health-v-1/)
- [Source schemas](https://developer.sailpoint.com/docs/api/get-source-schemas-v-1/)

The SailPoint API, product capabilities, and permissions can change. Check the current endpoint and tenant documentation when deploying.
