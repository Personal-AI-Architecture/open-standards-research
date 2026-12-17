---
id: sigstore-cosign
name: Sigstore cosign
summary: A signing tool from the Sigstore project. Keyless signing ties a signature to a sign-in identity and records it in a public log (Fulcio and Rekor). Offline or private use is not covered on the page read.
categories:
- permissions-security
- discovery-distribution
types:
- tool
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: To confirm before use.
- scope: Repository
  identifier: Apache-2.0
  verification: verified
  note: Apache-2.0 (repository license files checked 2026-12-16).
directory:
  section: implementations
  terms: Apache-2.0
  steward: OpenSSF
  portability: Can a new verifier check signatures offline?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: permissions-security
  research_status: unknown
  braindrive_status: candidate
  reason: Signing our own release files, with no keys to manage. The app could check the signature, or a pinned hash list, before it loads a built-in screen. Building block 13. [overview](https://docs.sigstore.dev/about/overview/)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: cosign-license
  url: https://github.com/sigstore/cosign/blob/main/LICENSE
  accessed: '2026-12-16'
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#sigstore-cosign
- id: ref-1
  url: https://docs.sigstore.dev/about/overview/
---

# Sigstore cosign

<!-- view -->
[permissions-security](../categories/permissions-security.md) · [discovery-distribution](../categories/discovery-distribution.md)

A signing tool from the Sigstore project. Keyless signing ties a signature to a sign-in identity and records it in a public log (Fulcio and Rekor). Offline or private use is not covered on the page read.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Sigstore cosign](../technologies/sigstore-cosign.md) | tool | permissions-security | unknown | candidate | Unknown |

**permissions-security** — Signing our own release files, with no keys to manage. The app could check the signature, or a pinned hash list, before it loads a built-in screen. Building block 13. [overview](https://docs.sigstore.dev/about/overview/)

Sources — [cosign-license](https://github.com/sigstore/cosign/blob/main/LICENSE) · [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#sigstore-cosign) · [ref-1](https://docs.sigstore.dev/about/overview/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** To confirm before use.

**Who's behind it.** Sigstore, under the OpenSSF and the Linux Foundation ([overview](https://docs.sigstore.dev/about/overview/)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
