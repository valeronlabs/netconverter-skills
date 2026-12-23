# Platform, role and format routing

Read the current [published support contract](https://netconverter.ai/docs/supported-vendors.html)
and the credential's live capabilities. Preserve disagreements as findings.
Record the device role, known model/software version, source format and selected
scope separately. A format token or recognized vendor does not prove a hardware
model, firmware release, supported feature set or effective inherited policy.

| Family | Source identity | Target identity / caveat |
|---|---|---|
| Cisco ASA firewall | `cisco_asa`, native ASA configuration | Source only; FTD CLI is not ASA |
| Cisco FMC firewall | `cisco_fmc`, selected-device collector snapshot ZIP | FMC JSON target is a different format; raw FMC export is not the collector snapshot |
| FortiGate firewall | `fortinet`, scoped FortiOS backup | Preserve VDOM; FortiManager is a collection/manager context |
| Palo Alto firewall | `palo_alto_set` or `palo_alto_xml` | Test SET and XML independently |
| Panorama firewall | `palo_alto_panorama`, selected scope | Preserve serial/VSYS, device group, inherited Shared policy/objects and templates |
| Check Point firewall | `check_point`, selected gateway/cluster handoff ZIP | Source only; policy packages/layers/install targets and Gaia captures matter |
| IOS-XE router | `cisco_ios_xe_router` | Router only |
| Junos router | `juniper_junos_router` (hierarchical) or `juniper_set_router` | Router only; preserve routing instances |
| IOS-XE switch | `cisco_ios_xe_switch` | Switch only |
| Junos switch | `juniper_junos_switch` (hierarchical) or `juniper_set_switch` | Switch only; SRX security configuration is excluded |
| Aruba CX switch | `aruba_cx_switch` | Switch only; BGP support is partial |
| ArubaOS switch | `aruba_os_switch` | Source only; do not confuse with CX |
| Cisco NX-OS switch | Not a source | `cisco_nxos_switch`: target-only server preview from Junos switches; not device qualified |

IOS-XE, Junos and Aruba CX have direct switch paths in both directions
between vendors. Check the exact Junos format. Do not insert an intermediate
conversion through CX. Check router paths separately. Juniper SRX is a firewall
and is not supported in either direction. If an SRX refusal names Junos, it
still refers to the SRX firewall; Junos routers and switches remain supported.
Never submit SRX input as a router or switch.

Read the guided status for the exact pair in `guided_migration.pairs` from
`get_account`, or in `feature_evidence.guided_state` from a `vendor_capability_lookup`
feature check with `target_vendor` and `technology`. A supported conversion path
can still have an unmeasured guided workflow. Keep `not_measured` distinct from a
measured `needs_review`. Preserve every job warning and review hold, even
on a previously measured path. When sources disagree on preview status
or direction, report both sources and verify the scope before planning
a cutover.

### Reading feature support

Use `vendor_capability_lookup` for the exact `feature`, source `vendor`,
`target_vendor` and `technology` when available. Keep the direction, format
and release in scope. Report three separate findings.

1. **Path.** `pair.supported` answers whether the direction is offered. Preserve
   refusals, preview limits and any
   `feature_evidence.guided_state`.
2. **Feature.** Check the returned match. For a specific feature, read
   `supported` and `support_level` alongside `feature_evidence` when present.
   Report its `scope`, `source_level` and `target_level`. Cite `ref` and
   `revision` if returned. A positive rating describes platform capability.
   Keep partial, workaround and deprecated ratings visible. Preserve explicit
   refusals. Otherwise treat a null verdict, missing endpoint evidence or a
   broader match as unknown for the requested pair.
3. **Output.** Even a guided pass leaves translation unverified when
   `output_verified` is null or absent. Preserve `review_required`. Check
   authorized job output and identify what still needs an engineer's review.

For an IOS-XE to Junos SET switch migration, check QinQ separately from VLANs.
For Junos to IOS-XE routers, check BFD separately from BGP. For redistribution,
verify the effective export filter against both allowed and excluded prefixes.

### NAT and port translation

For Check Point, FortiGate, PAN-OS and Cisco ASA, confirm each product's
version, NAT mode and policy scope. Seek cited guidance for that context. Trace
one flow before and after translation. For an inbound TCP mapping from
`203.0.113.8:8443` to `192.0.2.8:443`, identify the destination address or
object, service port and interfaces or zones matched by the NAT rule and by the
security policy or ACL separately. Include source translation if present.
Propose tests for the intended connection and a denied alternative. If the match
stage is unclear, flag it for review and withhold the rule recommendation.

### IOS-XE destination selection

When the connected server exposes it, use `vendor_capability_lookup` with
`vendor="cisco_ios_xe"`, `feature="target_profiles"` and the intended
`technology` (`router` or `switch`). REST clients can read `GET /capabilities`
and the matching destination's `target_profiles` entries. Match both
`target_model` and `target_version` to the user's intended deployment.
If the destination is unknown, a prescan can proceed and conversion waits for
the selection. If an installed client lacks the required fields, use an
available guided workflow or the portal with the user's agreement.

For guided work, inspect the prescan's `list_operations` result. When offered,
record `scope.iosxe_target_profile` through `propose_operations` with both
`target_model` and `target_version` in `parameters`. Use the current
`base_sha256`, validate the resulting revision and carry that revision through
review and submission. A direct conversion requires the same assessed pair.
Preserve the assessment revision and `device_validated` flag. A documented
and synthetic assessment leaves hardware and traffic verification open.

ASA, Check Point and ArubaOS are not targets. Cross-device-type conversions,
standalone FTD, Juniper SRX and Arista EOS are excluded. Cisco NX-OS is a
target-only server preview from `juniper_junos_switch` or `juniper_set_switch`
to `cisco_nxos_switch`, when the connected client/server exposes that path.
It is refused as a source and from other source families; do not relabel NX-OS
as IOS-XE. Output is not device validated and is capped at NEEDS_REVIEW; preserve
BLOCKED or any stricter hold. Exposed preview support does not establish platform
or client qualification. KB lookup enums do not grant a conversion path.
SCM is not a self-service target; refer the request to NetConverter support.
Offer an applicable supported path only when it preserves the user's intended
device role, or explain the manual alternative.

EIGRP has no automatic equivalent; an exposed EIGRP-to-OSPF operation requires
explicit choices and output review. Redundancy mechanisms, VPNs, security profiles,
manager inheritance and routing policy do not become equivalent merely because
the syntax converts.

Collection format support and workflow transport support are separate. A
connection that accepts uploaded file IDs can offer selected-device Check Point handoff and FMC
snapshot ZIP conversion or prescan when the connected client/server supports
that exact vendor, manifest and job type. Preserve the selected gateway/cluster
or FMC domain/device/policy scope and required capture evidence. An FMC package
(preview) can also be validated or optimized. A Panorama selected-device package
(firewall role) can be prescanned, validated or optimized, not converted. Check
Point handoff ZIPs can be prescanned or converted, not validated or optimized.
Any other ZIP is refused for prescan, validate and optimize. The connected client
and server must accept the package. Do not extend this to arbitrary manager ZIPs
or every guided operation. Inspect the completed prescan's catalog,
applicability and approval contract before proceeding; transport support is not
client qualification.
A direct ZIP conversion is not a guided pass. For native manager input, verify
that the selected scope can actually be expressed by this job type's schema;
never silently omit a requested device-group selector or widen to all.

