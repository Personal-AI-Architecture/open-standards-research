---
id: dbos-and-restate
name: DBOS and Restate
summary: Two durable runtimes. DBOS is a Postgres-backed Python library. Restate is a server for resilient applications.
categories:
- scheduling-workflows
types:
- runtime
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: DBOS Python library is MIT ([repo](https://github.com/dbos-inc/dbos-transact-py)). Restate's server is BSL 1.1 with an extra use grant that bars using it for a public Restate platform service, meaning a managed service where third parties register and run their own deployments ([license](https://github.com/restatedev/restate/blob/main/LICENSE)). Restate needs a license review for BrainDrive's hosting design before any use.
directory:
  section: pending
  terms: DBOS Python MIT, Restate BSL 1.1
  steward: DBOS and Restate
  portability: Which server uses require a separate license?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: scheduling-workflows
  research_status: unknown
  braindrive_status: candidate
  reason: Durable steps and schedules without Temporal. Building blocks 7, 10.
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#dbos-and-restate
- id: ref-1
  url: https://github.com/dbos-inc/dbos-transact-py
- id: ref-2
  url: https://github.com/restatedev/restate/blob/main/LICENSE
- id: ref-3
  url: https://github.com/dbos-inc
- id: ref-4
  url: https://github.com/restatedev/restate
---

# DBOS and Restate

<!-- view -->
[scheduling-workflows](../categories/scheduling-workflows.md)

Two durable runtimes. DBOS is a Postgres-backed Python library. Restate is a server for resilient applications.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [DBOS and Restate](../technologies/dbos-and-restate.md) | runtime | scheduling-workflows | unknown | candidate | Unknown |

**scheduling-workflows** — Durable steps and schedules without Temporal. Building blocks 7, 10.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#dbos-and-restate) · [ref-1](https://github.com/dbos-inc/dbos-transact-py) · [ref-2](https://github.com/restatedev/restate/blob/main/LICENSE) · [ref-3](https://github.com/dbos-inc) · [ref-4](https://github.com/restatedev/restate)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** DBOS Python library is MIT ([repo](https://github.com/dbos-inc/dbos-transact-py)). Restate's server is BSL 1.1 with an extra use grant that bars using it for a public Restate platform service, meaning a managed service where third parties register and run their own deployments ([license](https://github.com/restatedev/restate/blob/main/LICENSE)). Restate needs a license review for BrainDrive's hosting design before any use.

**Who's behind it.** DBOS: DBOS, Inc. Restate: Restate Software, Inc. and Restate GmbH, who hold the license ([DBOS](https://github.com/dbos-inc), [Restate](https://github.com/restatedev/restate)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 6
