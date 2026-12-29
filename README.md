# Market Skills

A product collection organized around the problems customers want to solve. Each category groups skills, tools, and agents around a type of problem. Planned categories describe future work without claiming products are ready.

## Categories

| Category | Customer problems | Products |
| --- | --- | --- |
| [Workspace](categories/workspace/) | Meetings, client delivery, team operations | Meeting Action Plan (Hub live) |
| [Home management](categories/home-management/) | Household bills, due dates, budgets, expenses | Planned |
| Expenses & finance | Business expense tracking, reconciliation, spending reports | Planned |
| Fitness & workouts | Workout planning, exercise logging, progress summaries | Planned |
| [SailPoint ISC Developer Skills](categories/sailpoint-isc-developer/) | Source connectors, campaigns, identity profiles, virtual appliances, and troubleshooting | Connector configuration (Hub live) |
| Coding | Code review, debugging, developer workflows | Planned |
| [STLC](categories/stlc/) | Test planning, test cases, defect triage, release readiness | Planned |
| Software development | Requirements, release planning, engineering handoffs | Planned |

Coding covers work on code; software development covers the broader product delivery process. Place a product where its primary buyer would look, and use tags in its listing for related categories. Expand or split categories when real products justify it.

## Products

| Product | Type | Outcome | Status |
| --- | --- | --- | --- |
| [ISC Promotion Planner](categories/sailpoint-isc-developer/migration/skills/isc-promotion-planner/SKILL.md) | Skill | Plan controlled promotion and verify access impact. | Draft |
| [ISC Configuration Inventory Diff](categories/sailpoint-isc-developer/migration/tools/isc-config-diff/README.md) | MCP tool | Compare normalized configuration inventories offline. | Prototype |
| [ISC Identity Profile Setup](categories/sailpoint-isc-developer/identity-profiles/skills/isc-identity-profile-setup/SKILL.md) | Skill | Plan identity profiles, mappings, correlation, and lifecycle settings. | Hub v1.0.0; format validated |
| [ISC Campaign Setup](categories/sailpoint-isc-developer/campaigns/skills/isc-campaign-setup/SKILL.md) | Skill | Plan and review certification campaign scope, reviewers, schedule, and remediation. | Hub v1.0.0; format validated |
| [ISC Source Inspector](categories/sailpoint-isc-developer/connectors/tools/isc-source-inspector/README.md) | MCP tool server | Inspect source summaries, health, and schemas using read-only API calls. | Local prototype; not connected |
| [ISC Connector Configuration](categories/sailpoint-isc-developer/connectors/skills/isc-connector-configuration/SKILL.md) | Skill | Plan and review source connector configuration using official documentation. | Hub v1.0.0; format validated |
| [Meeting Action Plan](categories/workspace/skills/meeting-action-plan/SKILL.md) | Skill | Turn meeting records into evidence-grounded actions and decisions. | Hub v0.0.1; manually tested with synthetic examples |

A skill is reusable agent guidance. A tool provides a concrete capability, often through an API or MCP server. An agent combines instructions and capabilities into a workflow; its packaging and distribution depend on the platform. Build whichever form best solves the problem, rather than making all three for every category.

## Use and distribution

Give an agent the relevant skill folder using its skill installation method, or supply its `SKILL.md` as instructions. MCP Market supports authoring or uploading a skill and importing a skill folder from GitHub. The repository is public. Existing Hub skills were uploaded manually; update them manually until a GitHub connection has been configured and verified. See [the release workflow](AGENTS.md). Verify the marketplace's current requirements for each product type before listing.

Choose a specific buyer and repeated task. Ship a usable result, test with realistic examples, and improve based on failures. Do not claim performance, compatibility, or commercial demand without evidence. Keep confidential customer material and credentials out of this repository.

All rights reserved unless a separate license is added. Decide repository visibility and distribution terms before publishing source: public repositories expose their contents, while marketplace buyers may receive downloadable copies.
