---
id: mcpb-signing-mcpb-bundles
name: MCPB signing (.mcpb bundles)
summary: A zip bundle with a manifest, used for desktop extensions. `mcpb sign` adds a PKCS#7 signature (needs an X.509 certificate and key). `mcpb verify` reports validity, issuer and a self-signed warning. The docs do not say which signers to trust, and the manifest has no checksum or signing fields.
categories:
- skills-plugins
- permissions-security
- discovery-distribution
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache-2.0 for new contributions, MIT for existing code.
directory:
  section: standards
  terms: Apache-2.0 and legacy MIT
  steward: MCP project
  portability: Will another host verify the bundle signature?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: skills-plugins
  research_status: unknown
  braindrive_status: candidate
  reason: 'A ready package format and signing tool for shared packages. The trust policy stays ours: show the owner a plain-language permission review at install, and treat a self-signed bundle as an unverified publisher. Building blocks 13, 15. [CLI](https://github.com/modelcontextprotocol/mcpb/blob/main/CLI.md), [manifest](https://github.com/modelcontextprotocol/mcpb/blob/main/MANIFEST.md)'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcpb-signing-mcpb-bundles
- id: ref-1
  url: https://github.com/modelcontextprotocol/mcpb/blob/main/CLI.md
- id: ref-2
  url: https://github.com/modelcontextprotocol/mcpb/blob/main/MANIFEST.md
- id: ref-3
  url: https://github.com/modelcontextprotocol/mcpb
---

# MCPB signing (.mcpb bundles)

<!-- view -->
[skills-plugins](../categories/skills-plugins.md) · [permissions-security](../categories/permissions-security.md) · [discovery-distribution](../categories/discovery-distribution.md)

A zip bundle with a manifest, used for desktop extensions. `mcpb sign` adds a PKCS#7 signature (needs an X.509 certificate and key). `mcpb verify` reports validity, issuer and a self-signed warning. The docs do not say which signers to trust, and the manifest has no checksum or signing fields.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCPB signing (.mcpb bundles)](../technologies/mcpb-signing-mcpb-bundles.md) | specification | skills-plugins | unknown | candidate | Unknown |

**skills-plugins** — A ready package format and signing tool for shared packages. The trust policy stays ours: show the owner a plain-language permission review at install, and treat a self-signed bundle as an unverified publisher. Building blocks 13, 15. [CLI](https://github.com/modelcontextprotocol/mcpb/blob/main/CLI.md), [manifest](https://github.com/modelcontextprotocol/mcpb/blob/main/MANIFEST.md)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcpb-signing-mcpb-bundles) · [ref-1](https://github.com/modelcontextprotocol/mcpb/blob/main/CLI.md) · [ref-2](https://github.com/modelcontextprotocol/mcpb/blob/main/MANIFEST.md) · [ref-3](https://github.com/modelcontextprotocol/mcpb)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache-2.0 for new contributions, MIT for existing code.

**Who's behind it.** The MCP project ([repo](https://github.com/modelcontextprotocol/mcpb)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
