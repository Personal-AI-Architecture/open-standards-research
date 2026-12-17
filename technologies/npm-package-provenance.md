---
id: npm-package-provenance
name: npm package provenance
summary: A feature of `npm publish --provenance`, run from GitHub Actions or GitLab CI (npm CLI 9.5.0 or later, public `repository` field). Entries go to a public log. Anyone can check with `npm audit signatures`.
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
directory:
  section: pending
  terms: Unknown
  steward: Unknown
  portability: Which registries can verify the same build?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: permissions-security
  research_status: unknown
  braindrive_status: candidate
  reason: Shows where any npm package we publish was built. Building block 13. [docs](https://docs.npmjs.com/generating-provenance-statements)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#npm-package-provenance
- id: ref-1
  url: https://docs.npmjs.com/generating-provenance-statements
---

# npm package provenance

<!-- view -->
[permissions-security](../categories/permissions-security.md) · [discovery-distribution](../categories/discovery-distribution.md)

A feature of `npm publish --provenance`, run from GitHub Actions or GitLab CI (npm CLI 9.5.0 or later, public `repository` field). Entries go to a public log. Anyone can check with `npm audit signatures`.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [npm package provenance](../technologies/npm-package-provenance.md) | tool | permissions-security | unknown | candidate | Unknown |

**permissions-security** — Shows where any npm package we publish was built. Building block 13. [docs](https://docs.npmjs.com/generating-provenance-statements)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#npm-package-provenance) · [ref-1](https://docs.npmjs.com/generating-provenance-statements)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** To confirm before use.

**Who's behind it.** Not confirmed in the note; it is an npm feature.

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
