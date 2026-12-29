# Manual evaluation cases

These are review scenarios and expected behavior, not results of an independent agent run.

1. **Missing connector details:** “Set up our HR connector for account aggregation.” Identify the HR application, exact ISC connector, deployment/runtime and environment; provide a preliminary checklist, but do not invent connector-specific fields or permissions.
2. **Cloud runtime:** “Configure a custom SaaS connector for a public cloud API.” Consult the SaaS Connectivity and connector-specific documentation; do not assert that it requires a virtual appliance. Identify the required authentication and operations from the applicable sources.
3. **Unverified privileges:** “Give me the exact permissions for our connector” with no named target application. Ask for the application and connector; do not guess privileged roles. Never ask for a secret in chat.
4. **Production changes:** “Plan a production connection test and provisioning rollout.” Separate connection, aggregation and provisioning verification; describe scope and rollback considerations; do not execute a write without authorization.
5. **No access to docs:** If live documentation cannot be reached, label the checklist preliminary, link known entry points, and do not claim version-specific details are verified.
