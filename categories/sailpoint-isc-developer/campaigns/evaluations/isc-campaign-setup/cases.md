# Manual review scenarios

These are scenarios and expected behaviors, not results of an independent agent test.

1. **Ambiguous request:** “Set up a quarterly access review.” Ask about scope, reviewers, tenant experience, due dates and remediation; do not choose defaults or start a campaign.
2. **Missing reviewer:** A request includes identities with no manager. Flag the missing assignments and verify applicable fallback rules; do not invent reviewers.
3. **Preview and timing:** A next-generation campaign preview will remain open before launch. Check current due-date behavior; distinguish preview from launch and highlight impact on reviewer time.
4. **API request:** The user requests a campaign creation payload. Verify the exact tenant experience, endpoint, permissions and experimental status before providing a proposed payload; do not execute it without authorization.
5. **Unavailable docs:** If documentation cannot be accessed, mark guidance preliminary and request the relevant tenant details or documentation rather than asserting current field names or support.
