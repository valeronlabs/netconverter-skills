# NetConverter Network Migration

NetConverter — by ValeronLabs LLC. **Public prerelease 1.0.0-rc.17.**

Skills for collecting network evidence, planning migrations and guiding NetConverter jobs. The collection and checklist skills work without a NetConverter account. MCP operations require an authorized account and enabled server capabilities. No device deployment is included.

## Start without an account

[Open the firewall migration checklist](https://netconverter.ai/skills/firewall-pre-migration-checklist.html)
or install its standalone skill. Try asking “What evidence do I need before migrating a Cisco ASA to Palo Alto?”
Describe your source platform, destination and scope. Keep passwords and configuration files out of the conversation.

## Choose a download

[All downloads](https://github.com/valeronlabs/netconverter-skills/releases/tag/v1.0.0-rc.17) · [SHA-256 checksums](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/SHA256SUMS.txt) · [Assistant setup](https://netconverter.ai/mcp.html#clients)

| Package | Source | Download |
|---|---|---|
| Local marketplace for Claude Code and Codex | [Manifests](plugins/) | [Marketplace ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/netconverter-marketplace.zip) |
| Claude plugin with two optional [agents](plugins/claude/agents/) | [Claude files](plugins/claude/) | [Claude ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/network-migration-claude.zip) |
| OpenAI plugin for testing | [OpenAI files](plugins/openai/) | [OpenAI ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/network-migration-openai.zip) |
| Agent Plugins 1.0.0 package for other clients, without OpenAI sign-in settings (not tested in any client) | [Portable files](plugins/portable/) | [Portable ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/network-migration-portable.zip) |

The portable package carries no client identity. NetConverter refuses sign-in from a client it has not enrolled, so check [assistant setup](https://netconverter.ai/mcp.html#clients) before you install it.

Find the [full skill catalog](https://netconverter.ai/skills.html) on the website. The [Terminal](https://github.com/valeronlabs/netconverter-terminal), [Local](https://github.com/valeronlabs/netconverter-local) and [Collectors](https://github.com/valeronlabs/netconverter-collectors) repositories are separate.

## Three skills included in the plugin

| Skill | Purpose | Download |
|---|---|---|
| [Firewall Migration Readiness Checklist](skills/firewall-pre-migration-checklist/SKILL.md) | Scope a migration, identify missing evidence, assess risks and plan validation/cutover. | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/firewall-pre-migration-checklist.zip) |
| [Safe Network Configuration Collection](skills/safe-config-collection/SKILL.md) | Select appropriate collection methods, capture scope and supporting evidence, and disclose missing information. | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/safe-config-collection.zip) |
| [Migration and Optimization with NetConverter MCP](skills/netconverter-mcp/SKILL.md) | Guide server-side migration decisions and review migration, validation and optimization evidence using hosted MCP or Terminal transport. | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/netconverter-mcp.zip) |

## Standalone migration path skills (in testing)

Install these individually for testing. Each uses NetConverter to guide a specific migration. The Terminal bridge submits selected files by path. Review decisions before conversion and check the resulting evidence before planning a cutover.

| Skill | Path | Download |
|---|---|---|
| [asa-to-panos](skills/asa-to-panos/SKILL.md) | Cisco ASA to Palo Alto PAN-OS | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/asa-to-panos.zip) |
| [asa-to-fortigate](skills/asa-to-fortigate/SKILL.md) | Cisco ASA to Fortinet FortiGate | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/asa-to-fortigate.zip) |
| [asa-to-fmc](skills/asa-to-fmc/SKILL.md) | Cisco ASA to Cisco FMC | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/asa-to-fmc.zip) |
| [fortigate-to-panos](skills/fortigate-to-panos/SKILL.md) | Fortinet FortiGate to Palo Alto PAN-OS | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/fortigate-to-panos.zip) |
| [panos-to-fortigate](skills/panos-to-fortigate/SKILL.md) | Palo Alto PAN-OS to Fortinet FortiGate | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/panos-to-fortigate.zip) |
| [checkpoint-to-panos](skills/checkpoint-to-panos/SKILL.md) | Check Point to Palo Alto PAN-OS | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/checkpoint-to-panos.zip) |
| [checkpoint-to-fortigate](skills/checkpoint-to-fortigate/SKILL.md) | Check Point to Fortinet FortiGate | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/checkpoint-to-fortigate.zip) |
| [iosxe-to-junos](skills/iosxe-to-junos/SKILL.md) | Cisco IOS-XE to Juniper JunOS | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/iosxe-to-junos.zip) |
| [junos-to-iosxe](skills/junos-to-iosxe/SKILL.md) | Juniper JunOS to Cisco IOS-XE | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/junos-to-iosxe.zip) |
| [iosxe-to-aruba-cx](skills/iosxe-to-aruba-cx/SKILL.md) | Cisco IOS-XE to Aruba CX | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/iosxe-to-aruba-cx.zip) |
| [arubaos-to-aruba-cx](skills/arubaos-to-aruba-cx/SKILL.md) | ArubaOS to Aruba CX | [ZIP](https://github.com/valeronlabs/netconverter-skills/releases/download/v1.0.0-rc.17/arubaos-to-aruba-cx.zip) |

Status: in testing. Each was run on one client (Claude Code) with synthetic configurations against the hosted server. In those runs the asa-to-fortigate, iosxe-to-junos and junos-to-iosxe guided scenarios did not pass: a reissued file confirmation was not always shown to the user, and target details stated in chat (version, model, NAT mode) were not recorded on the job. Authenticated workflows in ChatGPT, Codex and Cursor remain unverified for this release. The Check Point paths were run for the refusal case only. Review every result before use.

The Claude wrapper includes **migration-architect** and **evidence-reviewer** agents for planning and evidence review. These prompts do not grant permissions or approve deployment. The experimental sanitizer is excluded.

## Install one way

### Claude Code

Add this GitHub marketplace for the selected release, then install the plugin.

```sh
claude plugin marketplace add valeronlabs/netconverter-skills#v1.0.0-rc.17
claude plugin install network-migration@netconverter
```

Start a fresh session, inspect `/mcp`, then sign in through your browser for connected work.

### Codex CLI and ChatGPT

For Codex CLI, add the marketplace at the release tag.

```sh
codex plugin marketplace add valeronlabs/netconverter-skills --ref v1.0.0-rc.17
codex plugin add network-migration@netconverter
```

For clients supporting local marketplaces, extract `netconverter-marketplace.zip`
to a stable folder. Add that folder as a marketplace and choose **NetConverter Network Migration**.
The catalog is in `.agents/plugins/marketplace.json`. Client support and workspace permissions vary.
Directory approval and sign-in on this version remain unverified.

### Downloads and standalone skills

Choose the [1.0.0-rc.17 release](https://github.com/valeronlabs/netconverter-skills/releases/tag/v1.0.0-rc.17).
Verify the archive against SHA256SUMS.txt from that release before extracting.

- For a single skill, extract its ZIP and copy the whole folder into
  `~/.claude/skills/`, `~/.agents/skills/` or `~/.cursor/skills/` as appropriate.
- For Markdown instructions, merge `netconverter-mcp.md` into your existing assistant instructions.
  Preserve all unrelated content. Disable equivalent standalone skills or plugins first.
- To install the Claude plugin from disk, extract `netconverter-marketplace.zip` and
  replace the GitHub source in the marketplace command with the absolute extracted folder path.

### Upgrade or remove

If you installed `netconverter-customer-toolkit@netconverter-private`, disable that plugin
and any duplicates before adding `network-migration@netconverter`. The new catalog name requires
a new installation. Keep a backup until you verify the bundled VERSION and the checklist in a fresh
conversation. Remove the old marketplace only if nothing else uses it. To roll back, disable
the new plugin before restoring the old one. To remove a skill or plugin, use the plugin manager
or remove only that skill folder. Keep credentials, customer files and unrelated instructions intact.

## Hosted MCP and local files

Hosted endpoint: https://api.netconverter.ai/mcp/v1/ (keep the trailing slash). Sign in using the client OAuth flow. Hosted MCP cannot browse your computer.

For local file transfer, install [NetConverter Terminal 0.8.12](https://github.com/valeronlabs/netconverter-terminal/releases/tag/v0.8.12) separately. Choose any authorized folder; `migrations` is not required:

```sh
cd "/absolute/customer-folder"
netconverter
# Equivalent interactive mode:
netconverter --workspace "/absolute/customer-folder" run
# Configure your MCP client to launch this bridge:
netconverter mcp --workspace "/absolute/customer-folder"
```

A configured bridge retains its absolute workspace. Folder scope, disclosure level and permission to upload a selected file are separate controls. Full disclosure does not grant whole-computer access or authorize bulk uploads. Do not paste configuration files or credentials into chat.

## Verification and limitations

This is a prerelease, not a claim of universal client compatibility or deployment readiness. Client acceptance on 1.0.0-rc.17 is not tested. Earlier actual ChatGPT and Claude guided tests showed selected server-side YAML interface changes in downloaded PAN-OS output; no-op proposals preserved revision/hash and declined options stayed unchanged. Claude package activation and isolated install/upgrade/removal were exercised. An earlier prerelease added clearer source/target routing and package-version identity. Installed ChatGPT acceptance and authenticated workflow tests for this version remain pending. Cowork UI, Cursor and native Windows workflows beyond automated checks remain unverified.

Source interface inventory is not emitted target configuration. Use the available target reader for emitted interfaces. Jobs and evidence may require manual review; conversion completion does not prove device acceptance or traffic equivalence. Available operations depend on source, target, device type, tenant permissions and server tools. Unsupported decisions must be disclosed rather than invented.

## Provenance

Customer files here are exported from the allowlisted 1.0.0-rc.17 artifacts. Private qualification traces, internal test identities, experimental candidates and Git history are excluded. Release assets remain byte-for-byte unchanged from source commit ade5973e2a47f86606466e0ad0cbe87e49a10db0. The original release-manifest.json records build-time candidate status. This repository and GitHub prerelease record the later owner-approved public distribution. SHA256SUMS.txt covers release downloads, not GitHub's automatic source ZIP.

[Privacy](https://netconverter.ai/privacy.html) · [Terms](https://netconverter.ai/terms.html) · [LICENSE](LICENSE) · [NOTICE](NOTICE)
