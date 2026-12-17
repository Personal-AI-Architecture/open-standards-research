---
id: in-toto
name: in-toto
summary: A standard envelope for signed claims about how software was built. SLSA provenance uses it. The page says it is still under development.
categories:
- permissions-security
- discovery-distribution
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Not confirmed.
- scope: Repository
  identifier: Apache-2.0
  verification: verified
  note: Apache-2.0 (attestations) (repository license files checked 2026-12-16).
directory:
  section: emerging
  terms: Apache-2.0 (attestations)
  steward: CNCF
  portability: Can another verifier read the signed claim?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: permissions-security
  research_status: unknown
  braindrive_status: watching
  reason: Defer until there is a public update channel or other publishers. See also [The Update Framework (TUF)](the-update-framework-tuf.md). Building block 13. [repo](https://github.com/in-toto/attestation)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: attestation-license
  url: https://github.com/in-toto/attestation/blob/main/LICENSE
  accessed: '2026-12-16'
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#in-toto
- id: ref-1
  url: https://github.com/in-toto/attestation
---

# in-toto

<!-- view -->
[permissions-security](../categories/permissions-security.md) · [discovery-distribution](../categories/discovery-distribution.md)

A standard envelope for signed claims about how software was built. SLSA provenance uses it. The page says it is still under development.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [in-toto](../technologies/in-toto.md) | specification | permissions-security | unknown | watching | Unknown |

**permissions-security** — Defer until there is a public update channel or other publishers. See also [The Update Framework (TUF)](the-update-framework-tuf.md). Building block 13. [repo](https://github.com/in-toto/attestation)

Sources — [attestation-license](https://github.com/in-toto/attestation/blob/main/LICENSE) · [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#in-toto) · [ref-1](https://github.com/in-toto/attestation)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Not confirmed.

**Who's behind it.** A CNCF project ([repo](https://github.com/in-toto/attestation)).

**Original classification** — 3. If needed · Consider · BrainDrive phases 2
