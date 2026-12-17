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

The published matrix distinguishes direct Cisco–Junos router support from switch
paths through Aruba CX. Live capabilities can expose additional direct switch
paths and format-to-format paths. Do not hide these disagreements or claim that
an exposed path has been qualified.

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
or FMC domain/device/policy scope and required capture evidence. Do not extend
this to arbitrary manager ZIPs, ZIP validation/optimization, or every guided
operation. Inspect the completed prescan's catalog, applicability and approval
contract before proceeding; transport support is not client qualification.
A direct ZIP conversion is not a guided pass. For native manager input, verify
that the selected scope can actually be expressed by this job type's schema;
never silently omit a requested device-group selector or widen to all.

