# Product backlog

These are product hypotheses, not evidence of demand. Start with skills that can produce useful results from user-provided material; add tools when reliable access or repeatable calculations are needed, and agents when an end-to-end workflow warrants them. Prioritize based on customer feedback.

| Priority | Category | Product idea | Type | Buyer and outcome | Validation question |
| --- | --- | --- | --- | --- | --- |
| 1 | Workspace | Meeting Action Plan | Skill | Team leads turn meeting records into accountable follow-ups. | Will users trust the extracted commitments and pay for time saved? |
| 2 | Workspace | Client Discovery Brief | Skill | Agencies turn discovery notes into goals, scope, constraints, and open questions. | Does it reduce time to a client-ready brief? |
| 3 | Expenses & finance | Expense Report Prep | Skill | Freelancers organize supplied receipts and flag missing information. | Are totals and missing details reliable? |
| 4 | Fitness & workouts | Workout Log Summarizer | Skill | Gym-goers summarize their own logged sessions and identify gaps in the record. | Is the summary useful and faithful to the log? |
| 5 | Coding | Bug Reproduction Brief | Skill | Developers turn bug reports and evidence into reproducible steps and unknowns. | Can another developer reproduce the issue from the brief? |
| 6 | STLC | Release Readiness Brief | Skill | Teams synthesize supplied test results, known issues, and release decisions. | Does the brief accurately surface release blockers? |
| 7 | Expenses & finance | Receipt Data Extractor | Tool candidate | Extract structured receipt fields for review and reconciliation. | Does deterministic validation improve accuracy enough to justify a tool? |
| 8 | Workspace | Client Handoff Assistant | Agent candidate | Coordinate a handoff from supplied notes, commitments, and deliverables. | Does an end-to-end workflow outperform a standalone skill? |

Financial and fitness products should clearly state their scope, preserve user privacy, and avoid unsupported tax, investment, or medical conclusions. Validate category-specific claims and requirements before release.

## Release cadence

Aim for one small, useful skill per day when time permits. Before a listing, run realistic examples, document observed limitations, and review the marketplace's current terms. Prioritize customer feedback over a fixed release count.

## SailPoint ISC Developer Skills

Organize skills into connectors, campaigns, identity profiles, virtual appliances, and debugging. Build focused skills separately, grounded in current SailPoint documentation and tailored to the tenant and product features in use. Each needs its own realistic evaluation before release.

| Skill | Scope | Status |
| --- | --- | --- |
| Connector configuration | Configure and validate ISC sources using connector-specific guidance. | Draft |
| Campaign setup | Plan and configure access certification campaigns and reviewers. | Hub v1.0.0; format validated |
| Identity profile setup | Configure authoritative sources, identity attributes, correlation, and lifecycle considerations. | Draft |
| Virtual appliance setup | Plan deployment, cluster connectivity, and operational checks for VAs. | Planned |
| ISC debugging | Diagnose symptoms using redacted evidence and connector-specific documentation. | Planned |
| Configuration promotion | Plan dependency-aware migration, cutover controls, validation, and recovery. | Draft; inventory diff prototype |

## Home management and STLC ideas

| Category | Idea | Outcome |
| --- | --- | --- |
| Home management | Household Bill Organizer | Extract payees, amounts, due dates, and missing details from user-provided bills; do not make payments. |
| Home management | Household Expense Review | Categorize supplied expenses and flag duplicates or uncertain transactions for review. |
| STLC | Test Case Designer | Turn supplied requirements into traceable test cases and identify gaps. |
| STLC | Defect Triage Brief | Summarize evidence, reproduction steps, impact, and unresolved questions. |
