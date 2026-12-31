# NetConverter Network Migration

Use the three included skills to plan and review a migration.

- **Firewall Migration Readiness Checklist** helps you identify scope, evidence and cutover risks.
- **Safe Network Configuration Collection** explains which read-only inputs to collect.
- **Migration and Optimization with NetConverter MCP** helps you review supported paths, guidance and job findings once NetConverter has approved your account and you sign in.

The checklist and collection guide also work independently without an account.

## Get started

To install from a local marketplace, verify `netconverter-marketplace.zip` against
the release `SHA256SUMS.txt` and extract it into a new folder. Add that folder as a
local marketplace and install `network-migration@netconverter`. Check the bundled
VERSION before you start.

When the public repository’s default branch carries the version you want,
install it in Claude Code 2.1.275 or later with
`/plugin install network-migration --marketplace valeronlabs/netconverter-skills`.
For other supported clients, use the [installation guide](https://netconverter.ai/skills/install.html).
Start a fresh conversation after enabling the plugin.
Try asking “What evidence do I need for a Cisco ASA to Palo Alto migration?”
Use your browser to sign in to NetConverter when prompted. The hosted tools, knowledge
questions included, answer once NetConverter has approved your account; until then you
see a waiting-for-approval message. Then ask for a cited explanation of how a feature
maps to your target. Review any proposed changes before approving them.

Never paste passwords, API keys or configuration files into chat.
The hosted connection cannot browse your computer. To work with a local file,
install NetConverter Terminal separately and choose an authorized workspace with
`netconverter mcp --workspace "/absolute/customer-folder"`. Confirm each selected
upload. Installing this plugin grants no upload permission and deploys nothing to devices.

Claude clients that support agents can use the Migration Architect and Evidence Reviewer
for planning and review. Agents cannot grant permissions or approve changes.

## Upgrade or remove

Back up existing instructions. Disable the previous plugin and any duplicate standalone skills.
If you previously installed `netconverter-customer-toolkit@netconverter-private`, add the
`netconverter` marketplace and install `network-migration`. Verify the bundled VERSION
and skill activation in a fresh conversation. To roll back, disable the new plugin before
restoring the old copy. Use the plugin manager to uninstall. Preserve unrelated instructions,
customer files and credentials.

[Support](https://netconverter.ai/support.html) ·
[Privacy](https://netconverter.ai/privacy.html) ·
[Terms](https://netconverter.ai/terms.html) ·
[Toolkit source](https://github.com/valeronlabs/netconverter-skills) ·
[Terminal downloads](https://github.com/valeronlabs/netconverter-terminal)
