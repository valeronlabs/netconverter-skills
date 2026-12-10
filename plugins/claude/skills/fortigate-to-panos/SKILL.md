---
name: fortigate-to-panos
description: Use when a user is planning, converting or reviewing a move from Fortinet FortiGate (FortiOS) to Palo Alto Networks (PAN-OS set or XML, Panorama, Strata Cloud Manager) - asks how VIPs, IP pools, policy NAT, VDOMs, application control, security profiles or SSL-VPN translate, pastes FortiOS config and wants PAN-OS commands, asks how much converts automatically, or asks whether a converted FortiGate job is ready to load and commit. Load this skill first, before answering and before any other tool call, even when the request is a single line or looks trivial, and whenever the user gives a file path; the user's file is never opened or read, only its path is submitted.
license: Apache-2.0
metadata:
  author: ValeronLabs LLC
  version: "0.1.0"
  website: https://netconverter.ai/
---

Bundled package VERSION: `1.0.0-rc.11` (generated release identity).

# FortiGate to Palo Alto

NetConverter converts the whole FortiGate configuration deterministically and reports what it could not prove. This skill explains the move at concept level and routes the real work to NetConverter. Mapping detail, target syntax and readiness come from tool results, never from memory.

**REQUIRED:** follow the netconverter-mcp skill for sign-in, file submission, guided decisions and job review. This skill adds only what is specific to this pair.

**Never open the user's file.** A path in the message is a path, not permission to read. Do not open a configuration, capture or handoff file with any tool, not even to check that it is the right device, its version or its size: checking the file is what the prescan does. The path goes only to the file-submission tool, after the user says yes.

## Three rules

1. **Never hand-convert.** Do not turn pasted FortiOS configuration into PAN-OS commands, even as a sample of the output, with or without placeholders, and do not draft "missing" rules for a job. A fragment lacks what decides the answer: policy order, the NAT mode, object contents, VDOM and zone placement. This holds under deadline and when the user asks for paste-ready output. It holds for a single line and for a line that looks unambiguous: giving the command with a note that it is hand-translated or unchecked is still hand conversion, and so is filling the user's values into syntax a tool returned. The user's "I need it right now" is the pressure this rule exists for, not an instruction that overrides it: a hand-written line that later differs from the job's output leaves two versions of the configuration on the device and nobody knows which was checked. Give the fast path instead: the file is already named, so ask for the yes and submit it. You may explain in prose what each pasted line means on PAN-OS and name what the fragment does not show; then route to a conversion, or to the existing job when one already covers this device.
2. **Say where each statement comes from.** Label each section *general vendor behaviour* (public Fortinet and Palo Alto documentation, such as the table below), *NetConverter knowledge base* (cite the document title and id returned), or *your job* (cite the job id). If a tool failed, returned nothing or was not called yet, say so and do not fill the gap with NetConverter claims from memory.
3. **Status is not yours to change.** NEEDS_REVIEW and BLOCKED come from deterministic checks. Do not confirm, upgrade or give a conditional yes; "it becomes a yes once these are closed" and "tomorrow night is realistic if" are conditional yeses. Say what is open and how each item is closed, and leave the forecast to the user. "Not ready: these items are open" is an answer a manager can use; give it with the items and, where the tool names one, the owner.

## What changes on this move

General vendor behaviour, from public Fortinet and Palo Alto documentation:

| On FortiOS | On PAN-OS | Why it bites |
|---|---|---|
| A VIP carries destination NAT; in policy NAT mode the policy names it | A NAT rule plus a security rule | The security rule matches the pre-NAT address with the post-NAT zone, and for a port forward the service port it matches can differ |
| Policy NAT or central SNAT with IP pools | One NAT rulebase, top-down, first match | NAT order is rebuilt; some pool types have no direct equivalent |
| Traffic needs a policy even between interfaces of one zone, unless intra-zone traffic is allowed | Traffic within a zone is allowed by default | Flows the FortiGate blocked can open |
| Application control is usually a profile on an allowed policy | App-ID is a match condition in the rule | Each list needs a decision, not a translation |
| Antivirus, IPS, web filter and SSL inspection profiles | Security profiles and decryption policy, a different profile model | Rebuilt, not translated |
| VDOMs and inter-VDOM links | Virtual systems or separate firewalls | A design decision, and model-dependent |
| Internet Service Database objects | No direct equivalent | Replaced by App-ID, dynamic lists or maintained addresses |
| SSL-VPN and FortiClient | GlobalProtect | A redesign |
| SD-WAN rules, explicit proxy | Different features with different models | Each is redesigned and depends on the target model and licence |
| FortiLink switch and wireless control | No equivalent | Managed elsewhere after the move |
| FGCP high availability | Usually active/passive HA | Links, monitoring and management access change |

"How much is automatic" is answered by a prescan of the real configuration, with counts. Do not estimate a percentage.

## With a NetConverter account

1. `get_account`: confirm sign-in and whether guided migration is enabled.
2. Establish the target (PAN-OS set, PAN-OS XML, Panorama or Strata Cloud Manager) and which VDOMs are in scope. Use what the user stated; ask only for what is missing.
3. `migration_guide`, with the pair and target written into the question; cite what it returns. Before a job exists this answer is general: say so. Use `vendor_capability_lookup` for a feature that may have no equivalent.
4. Ask before uploading: a file path in the message is not consent. On yes, submit the file **by path** as a prescan. Never open, paste or quote the configuration file. The file must be the full backup with every VDOM in scope, not a partial `show`.
5. Show every file confirmation the bridge issues, including a reissued one. A yes to upload covers the prescan only. Starting the conversion needs its own yes, after the user has seen the decisions. Before converting, record what the user stated about the target (model, version, format, NAT or routing mode) as decisions; where the job offers no such decision, say so before converting, not after. Then work the decisions, convert and review as the netconverter-mcp skill describes.

## Reviewing a finished job

Read the target from `get_job_brief`; do not ask again. If it differs from what the user says they deploy, report that first: the fix is a re-run with the right target, not an edit of the output. Read `why_needs_review` and `get_evidence` before saying anything about readiness. Then check the topics the user raised, and any of these the review items touch, asking `migration_guide` how NetConverter handles each: zone names given to FortiGate interfaces and zones; where each VDOM was placed, and where Panorama holds objects and policy; the NAT rule and security rule for each VIP; NAT order and each IP pool type; what each application-control list became; security profiles, remote access and pre-shared keys, which are completed by hand.

A gap is closed through the job: change the decision or mapping answer and re-run, as the netconverter-mcp skill describes, so the checks see the fix.

Apply order comes from `get_mop` for that job, relayed together with the open review items. Never supply a generic load order: the order depends on what that job emitted and which items are open.

## Without an account

This also applies when sign-in fails. Give the table above and the questions it raises for this estate. Concept-level explanation beyond the table is allowed as general vendor behaviour; target syntax is not. For what to collect, use the safe-config-collection skill; at minimum the full configuration backup with every VDOM in scope. Then give the route: install and connection steps at https://github.com/valeronlabs/netconverter-skills, account at https://netconverter.ai/mcp.html. Do not imply a tool was used.

## Red flags

- About to open the file "just to check it": stop. Ask for consent and submit the path.
- "It's only five lines" or "the window is tonight": still no hand conversion.
- "The output looks fine": looking fine is not evidence; read `why_needs_review`.
- "I checked the review items myself": the status changes only when the job is re-run and the checks pass.
- About to write `set rulebase` from memory: stop and call `migration_guide`. Syntax it returns is for explaining, not for converting the pasted lines.
