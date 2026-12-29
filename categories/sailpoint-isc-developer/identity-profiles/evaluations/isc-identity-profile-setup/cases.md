# Evaluation scenarios

These are expected behaviors for future testing, not independent test results.

1. A request to create an employee profile without a source schema should elicit source, identifiers, mappings and lifecycle inputs without invented fields.
2. Two authoritative sources share people: flag priority and overlap, and verify the tenant's actual priority configuration.
3. A proposed UID may be duplicated: do not infer uniqueness from a small sample; flag identity exceptions and ask how uniqueness will be verified.
4. A lifecycle state changes access: identify downstream provisioning and processing impacts; do not apply a change without the relevant authorization.
5. If official docs or tenant access are unavailable, label instructions preliminary and avoid claims about exact tenant behavior.
