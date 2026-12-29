# Skill release workflow

The repository is public at the user’s request. Treat it as the source of truth for skill content; never commit credentials, private tenant data, or confidential records.

After creating a skill, validate it and create its MCP Market Hub entry. Hub's folder-upload flow has published immediately in the past; use a draft-capable creation flow when available and check the resulting status. Do not assume that uploading creates a draft. Marketplace sale listings are a separate step.

After updating an existing skill, validate the change, commit and push the repository, and manually update the corresponding Hub skill or trigger its GitHub sync unless automatic sync has been verified to be enabled. On the current Free plan, GitHub-linked skills require manual sync. Publish a new Hub version for an already published skill, using a different version number when the UI allows, and verify the saved content and displayed version. For a skill that is still unpublished, save the updated draft instead of making it live unless the user asks to publish it. If a Hub update cannot be completed, report the blocker and do not claim it is synced.

Do not publish a marketplace listing for sale or change its price without the user's authorization. When GitHub sync is configured, verify its actual update and publication behavior before replacing the manual workflow.
