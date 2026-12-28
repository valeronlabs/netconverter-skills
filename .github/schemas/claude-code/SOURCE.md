# Source of these schemas

Unmodified copies of the community schemas for Claude Code plugin files, fetched on
2026-12-28 and identical to https://github.com/SchemaStore/schemastore at commit
`0e955735729c123ce4fe1c0f19f7dfb2c248c4ca`.

| File | Source URL | SHA-256 |
|---|---|---|
| `plugin.schema.json` | https://json.schemastore.org/claude-code-plugin-manifest.json | `b86168a7ad264150c713476e2693fa2399ad90e4f7ec29ee038644c2c950e799` |
| `marketplace.schema.json` | https://json.schemastore.org/claude-code-marketplace.json | `42c3f80413638e93a420256d942f409104b651379b9ac2451cc636f581de2ffc` |

License: Apache License 2.0. The Claude manifests declare no `$schema` themselves, so
these are the closest published reference. They accept unknown fields.

They are used for validation only and are not part of any release package. Do not edit
them: the packaging tests pin their SHA-256.
