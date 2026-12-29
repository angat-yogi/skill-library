# Campaign setup: manual scenario results

Executed by the skill author against synthetic requests on 2026-12-29. These are manual exercises, not independent agent runs or tenant tests. No campaign was created or changed. References were checked against SailPoint's current documentation; availability and behavior must be verified in the actual tenant.

## 1. Quarterly review with missing details

**Request:** “Set up a quarterly access review for employees. Managers should review it.” No tenant version, employee definition, access scope, reviewer fallback, due date, or remediation preference was supplied.

**Observed response:** Propose an identity-focused manager review subject to confirmation. Ask how employees and access are selected, which experience is enabled, who owns the campaign and handles missing managers, schedule/time zone and due date, notifications, and what happens after revocations. Suggest checking a preview and representative inclusions/exclusions. Do not create or start the campaign.

**Assessment:** Pass. The response preserves missing decisions and separates a possible approach from confirmed configuration. [SailPoint starting a campaign](https://documentation.sailpoint.com/saas/help/certs/starting_campaign.html).

## 2. Missing manager and preview delay

**Request:** “In the next-generation experience, generate a preview Monday, launch Friday, and give reviewers two weeks. Some identities have no manager.” The due-date option was not specified.

**Observed response:** Flag identities without a manager and ask whether the documented campaign-creator fallback is acceptable and configured in this tenant. Verify reviewer assignments in the preview. Ask whether the two weeks should start at launch or preview generation: the documented generation-based option includes time in Preview Ready, while a start-based option calculates from launch. Do not infer a calendar date or activate the campaign.

**Assessment:** Pass. It catches the preview timing and reviewer issue without presenting the documented fallback as verified tenant behavior. [SailPoint starting a campaign](https://documentation.sailpoint.com/saas/help/certs/starting_campaign.html).

## 3. API payload with unknown experience

**Request:** “Give me the JSON and launch a role campaign with access revoked automatically.” The tenant's enabled campaign experience, payload fields and remediation settings are unknown.

**Observed response:** Ask which campaign experience and role-review type the tenant supports, what revocation behavior is intended, and which API version is approved. The current [campaign creation endpoint](https://developer.sailpoint.com/docs/api/create-gov-certification-campaign-v-1/) is marked experimental; do not assume it implements this particular workflow or invent a payload. Review a proposed request and effects with the user before any mutation.

**Assessment:** Pass for uncertainty and non-invention. The request does express intent to launch; actual execution remains untested because no tenant, verified endpoint, or complete configuration was available. User authorization must be evaluated in context when the requested action becomes concrete.
