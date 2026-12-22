---
id: opentelemetry
name: OpenTelemetry
summary: The shared trace format. Both PydanticAI and Strands emit it, and GenAI conventions now live in a separate official repo.
categories:
- observability-evals
types:
- standard
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: The spec and the semantic conventions repos are Apache 2.0 ([spec](https://github.com/open-telemetry/opentelemetry-specification), [conventions](https://github.com/open-telemetry/semantic-conventions)).
directory:
  section: standards
  terms: Apache-2.0 (spec)
  steward: CNCF
  portability: Can you switch collectors without losing traces?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: observability-evals
  research_status: unknown
  braindrive_status: candidate
  reason: 'Execution evidence for owners. Phase 2 use: its GenAI and MCP conventions give field names for the activity record, such as the `execute_tool` span (`gen_ai.tool.name`, `gen_ai.tool.call.id`, `error.type`) and spans named like `tools/call <tool>`. They are still marked Development, so names may change; pin them in one file. Tool arguments and results are opt-in because they may hold sensitive information, so leave them out by default. Building block 8. [spec repo](https://github.com/open-telemetry/opentelemetry-specification)'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#opentelemetry
- id: ref-1
  url: https://github.com/open-telemetry/opentelemetry-specification
- id: ref-2
  url: https://github.com/open-telemetry/semantic-conventions
- id: ref-3
  url: https://www.cncf.io/projects/opentelemetry/
---

# OpenTelemetry

<!-- view -->
[observability-evals](../categories/observability-evals.md)

The shared trace format. Both PydanticAI and Strands emit it, and GenAI conventions now live in a separate official repo.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [OpenTelemetry](../technologies/opentelemetry.md) | standard | observability-evals | unknown | candidate | Unknown |

**observability-evals** — Execution evidence for owners. Phase 2 use: its GenAI and MCP conventions give field names for the activity record, such as the `execute_tool` span (`gen_ai.tool.name`, `gen_ai.tool.call.id`, `error.type`) and spans named like `tools/call <tool>`. They are still marked Development, so names may change; pin them in one file. Tool arguments and results are opt-in because they may hold sensitive information, so leave them out by default. Building block 8. [spec repo](https://github.com/open-telemetry/opentelemetry-specification)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#opentelemetry) · [ref-1](https://github.com/open-telemetry/opentelemetry-specification) · [ref-2](https://github.com/open-telemetry/semantic-conventions) · [ref-3](https://www.cncf.io/projects/opentelemetry/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** The spec and the semantic conventions repos are Apache 2.0 ([spec](https://github.com/open-telemetry/opentelemetry-specification), [conventions](https://github.com/open-telemetry/semantic-conventions)).

**Who's behind it.** A community open-source project. It became a CNCF graduated project in May 2026 ([CNCF](https://www.cncf.io/projects/opentelemetry/), per Codex review 2026-11-07).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 5
