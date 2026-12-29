# Sandbox test plan

Status: prepared; not run against a tenant. The server is not deployed to MCP Market and its hosted access controls and secret storage remain unverified.

## Before connecting

- Obtain the sandbox API origin from the tenant administrator or SailPoint's tenant settings. The prototype currently supports only `https://<tenant>.api.identitynow.com`; if the sandbox uses a different SailPoint domain, verify the official tenant-specific endpoint before changing the allowlist. Never disable origin validation.
- Confirm that the administrator authorizes a read-only integration and selects an appropriate test source. Identify the least-privileged credential and any tenant-specific user-level restrictions. SailPoint documents `idn:sources:read` for source health and `idn:source-schema:read` for schema reads; confirm each endpoint and credential type in the current API documentation. Some endpoints require user context even with a scope. Do not use `sp:scopes:all` as a default or grant write access just to make a test pass.
- Choose a secure, approved credential-storage method. The existing server can read a short-lived access token, or client ID and client secret, from environment variables or mounted secret files. Use only a protected location outside this public repository; never paste credentials into chat, commands that expose them in shell history, logs, or source files. The client-credentials request uses a form body.
- Confirm that the test source and its metadata are appropriate to share with the authorized MCP client. Read-only metadata may still be sensitive.

## Local verification

1. Run the project's automated tests without tenant credentials. They use synthetic data.
2. In an isolated local process, supply the approved tenant origin and credentials through the chosen secret mechanism. Confirm outbound TLS, origin validation, and credential permissions.
3. Connect a local MCP client over stdio; call `list_sources` with a small limit. Pick the approved test source. Verify IDs and names in the SailPoint UI without recording tenant data in this repository.
4. Call `get_source`, `get_source_health`, and `list_source_schemas` for that source. Compare selected fields with the tenant UI and current API docs. Record only pass/fail, HTTP status, and redacted diagnostics. A recorded health status is not a connection test.
5. Verify that missing permissions produce an understandable failure, that disallowed or untrusted hostnames and redirects are rejected, and that connector attributes and secrets are absent from output. Treat 401/403 as an authorization issue to investigate; do not broaden privileges automatically. Avoid running any write or aggregation operation.
6. Revoke temporary credentials when testing is complete and follow the tenant's incident and rotation practices if a secret was exposed.

## Hub readiness

Before connecting a real tenant to hosted infrastructure, verify MCP Market's supported deployment and transport, gateway authentication, per-user authorization, TLS, secret storage, logging, and revocation. Test these with synthetic credentials and unauthorized requests. The current loopback HTTP bearer adapter is not a production or multi-tenant hosting solution. After the hosted instance is verified, connect it to the SailPoint toolkit and confirm only the four read-only tools appear. A Hub connection may require additional account permissions or a plan upgrade.

## Official references

- [SailPoint API authentication](https://developer.sailpoint.com/docs/api/authentication/)
- [Source API overview](https://developer.sailpoint.com/docs/api/sources/)
- [Source health endpoint](https://developer.sailpoint.com/docs/api/get-source-health-v-1/)
- [Source schemas endpoint](https://developer.sailpoint.com/docs/api/get-source-schemas-v-1/)
- [MCP Market custom deployment](https://docs.mcpmarket.com/docs/mcp-servers/deploying-a-custom-mcp-server)
