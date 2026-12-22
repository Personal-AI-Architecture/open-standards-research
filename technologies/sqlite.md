---
id: sqlite
name: SQLite
summary: A single-file, cross-platform database with ACID transactions and an enduring open format (per Codex review 2026-11-07).
categories:
- memory-storage
types:
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Public domain ([about](https://sqlite.org/about.html), per Codex review 2026-11-07).
directory:
  section: implementations
  terms: Public domain
  steward: SQLite and Hwaci
  portability: Can another application open the database file?
self_hostable: 'yes'
last_reviewed: null
use_cases:
- id: memory-storage
  research_status: unknown
  braindrive_status: candidate
  reason: A default owner store for manifests, claims and indexes, with files staying canonical where appropriate. Building block 5. [about](https://sqlite.org/about.html)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#sqlite
- id: ref-1
  url: https://sqlite.org/about.html
---

# SQLite

<!-- view -->
[memory-storage](../categories/memory-storage.md)

A single-file, cross-platform database with ACID transactions and an enduring open format (per Codex review 2026-11-07).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [SQLite](../technologies/sqlite.md) | software | memory-storage | unknown | candidate | Unknown |

**memory-storage** — A default owner store for manifests, claims and indexes, with files staying canonical where appropriate. Building block 5. [about](https://sqlite.org/about.html)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#sqlite) · [ref-1](https://sqlite.org/about.html)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Public domain ([about](https://sqlite.org/about.html), per Codex review 2026-11-07).

**Who's behind it.** SQLite and Hwaci ([about](https://sqlite.org/about.html)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 1, 5
