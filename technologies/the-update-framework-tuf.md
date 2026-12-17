---
id: the-update-framework-tuf
name: The Update Framework (TUF)
summary: A specification for securing software updates against rollback and repository compromise. The review gives the current spec as 1.0.37 (per Codex review 2026-11-07).
categories:
- permissions-security
- discovery-distribution
types:
- tool
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Community Specification License; implementations such as Python TUF are Apache-2.0 ([spec](https://theupdateframework.github.io/specification/latest/), per Codex review 2026-11-07).
directory:
  section: standards
  terms: Community Specification License
  steward: CNCF
  portability: Who controls the keys when the update host changes?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: permissions-security
  research_status: unknown
  braindrive_status: candidate
  reason: 'Securing desktop, plugin and self-host image updates. Phase 2 note: heavy to run, so defer it until there is a public update channel or other publishers. Building block 13. [spec](https://theupdateframework.github.io/specification/latest/)'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#the-update-framework-tuf
- id: ref-1
  url: https://theupdateframework.github.io/specification/latest/
---

# The Update Framework (TUF)

<!-- view -->
[permissions-security](../categories/permissions-security.md) · [discovery-distribution](../categories/discovery-distribution.md)

A specification for securing software updates against rollback and repository compromise. The review gives the current spec as 1.0.37 (per Codex review 2026-11-07).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [The Update Framework (TUF)](../technologies/the-update-framework-tuf.md) | tool | permissions-security | unknown | candidate | Unknown |

**permissions-security** — Securing desktop, plugin and self-host image updates. Phase 2 note: heavy to run, so defer it until there is a public update channel or other publishers. Building block 13. [spec](https://theupdateframework.github.io/specification/latest/)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#the-update-framework-tuf) · [ref-1](https://theupdateframework.github.io/specification/latest/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Community Specification License; implementations such as Python TUF are Apache-2.0 ([spec](https://theupdateframework.github.io/specification/latest/), per Codex review 2026-11-07).

**Who's behind it.** A CNCF graduated project ([spec](https://theupdateframework.github.io/specification/latest/), per Codex review 2026-11-07).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 4, 5
