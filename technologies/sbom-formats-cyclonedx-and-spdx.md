---
id: sbom-formats-cyclonedx-and-spdx
name: SBOM formats (CycloneDX and SPDX)
summary: Two standard formats for listing what is inside a piece of software. CycloneDX 1.7 was released on 21 October 2025 and is standard ECMA-424. SPDX 3.0 is the other; its ISO/IEC 5962:2021 number covers SPDX 2.x, and is unverified for 3.0. Tools that generate them (such as Syft and cdxgen) were not researched.
categories:
- permissions-security
- discovery-distribution
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: 'CycloneDX: Apache-2.0. SPDX: to confirm before use.'
directory:
  section: standards
  terms: CycloneDX Apache-2.0, SPDX unchecked
  steward: OWASP and Ecma (CycloneDX)
  portability: Which fields survive format conversion?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: permissions-security
  research_status: unknown
  braindrive_status: candidate
  reason: A list of package contents to publish with each release. Pick one format. Building block 13. [CycloneDX](https://github.com/CycloneDX/specification), [SPDX](https://spdx.dev/use/specifications/)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#sbom-formats-cyclonedx-and-spdx
- id: ref-1
  url: https://github.com/CycloneDX/specification
- id: ref-2
  url: https://spdx.dev/use/specifications/
---

# SBOM formats (CycloneDX and SPDX)

<!-- view -->
[permissions-security](../categories/permissions-security.md) · [discovery-distribution](../categories/discovery-distribution.md)

Two standard formats for listing what is inside a piece of software. CycloneDX 1.7 was released on 21 October 2025 and is standard ECMA-424. SPDX 3.0 is the other; its ISO/IEC 5962:2021 number covers SPDX 2.x, and is unverified for 3.0. Tools that generate them (such as Syft and cdxgen) were not researched.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [SBOM formats (CycloneDX and SPDX)](../technologies/sbom-formats-cyclonedx-and-spdx.md) | specification | permissions-security | unknown | candidate | Unknown |

**permissions-security** — A list of package contents to publish with each release. Pick one format. Building block 13. [CycloneDX](https://github.com/CycloneDX/specification), [SPDX](https://spdx.dev/use/specifications/)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#sbom-formats-cyclonedx-and-spdx) · [ref-1](https://github.com/CycloneDX/specification) · [ref-2](https://spdx.dev/use/specifications/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** CycloneDX: Apache-2.0. SPDX: to confirm before use.

**Who's behind it.** CycloneDX: OWASP and Ecma TC54. SPDX: not confirmed.

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
