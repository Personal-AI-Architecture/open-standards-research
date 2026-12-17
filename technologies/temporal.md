---
id: temporal
name: Temporal
summary: A durable workflow engine. Temporal Schedules is its scheduling feature.
categories:
- scheduling-workflows
types:
- runtime
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: The server is MIT; cloud terms are separate ([repo](https://github.com/temporalio/temporal)).
directory:
  section: implementations
  terms: MIT server, cloud separate
  steward: Temporal Technologies
  portability: Can in-flight work move to a new server?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: scheduling-workflows
  research_status: unknown
  braindrive_status: candidate
  reason: Lets long tasks and schedules survive crashes. Building blocks 7, 10. rows 6 and 10
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#temporal
- id: ref-1
  url: https://github.com/temporalio/temporal
---

# Temporal

<!-- view -->
[scheduling-workflows](../categories/scheduling-workflows.md)

A durable workflow engine. Temporal Schedules is its scheduling feature.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Temporal](../technologies/temporal.md) | runtime | scheduling-workflows | unknown | candidate | Unknown |

**scheduling-workflows** — Lets long tasks and schedules survive crashes. Building blocks 7, 10. rows 6 and 10

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#temporal) · [ref-1](https://github.com/temporalio/temporal)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** The server is MIT; cloud terms are separate ([repo](https://github.com/temporalio/temporal)).

**Who's behind it.** Temporal Technologies, a startup by the creators of Cadence ([repo](https://github.com/temporalio/temporal)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 5, 6
