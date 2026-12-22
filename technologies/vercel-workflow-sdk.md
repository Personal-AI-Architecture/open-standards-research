---
id: vercel-workflow-sdk
name: Vercel Workflow SDK
summary: Vercel's durable function library for TypeScript. Eve is built on it. It self-hosts through the official Postgres world, `@workflow/world-postgres`, described as a production-ready self-hosted backend for Docker, Kubernetes and VMs ([docs](https://workflow-sdk.dev/worlds/postgres), per Codex review 2026-11-07).
categories:
- scheduling-workflows
types:
- library
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache 2.0 ([repo](https://github.com/vercel/workflow)).
directory:
  section: implementations
  terms: Apache-2.0
  steward: Vercel
  portability: Can you resume workflows on a self-hosted backend?
self_hostable: 'yes'
last_reviewed: null
use_cases:
- id: scheduling-workflows
  research_status: unknown
  braindrive_status: candidate
  reason: Durable waits, retries and resume. Building blocks 7, 10. [repo](https://github.com/vercel/workflow)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-workflow-sdk
- id: ref-1
  url: https://workflow-sdk.dev/worlds/postgres
- id: ref-2
  url: https://github.com/vercel/workflow
---

# Vercel Workflow SDK

<!-- view -->
[scheduling-workflows](../categories/scheduling-workflows.md)

Vercel's durable function library for TypeScript. Eve is built on it. It self-hosts through the official Postgres world, `@workflow/world-postgres`, described as a production-ready self-hosted backend for Docker, Kubernetes and VMs ([docs](https://workflow-sdk.dev/worlds/postgres), per Codex review 2026-11-07).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Vercel Workflow SDK](../technologies/vercel-workflow-sdk.md) | library | scheduling-workflows | unknown | candidate | Unknown |

**scheduling-workflows** — Durable waits, retries and resume. Building blocks 7, 10. [repo](https://github.com/vercel/workflow)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-workflow-sdk) · [ref-1](https://workflow-sdk.dev/worlds/postgres) · [ref-2](https://github.com/vercel/workflow)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache 2.0 ([repo](https://github.com/vercel/workflow)).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/workflow)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 5, 6
