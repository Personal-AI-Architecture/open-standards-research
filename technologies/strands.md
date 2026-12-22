---
id: strands
name: Strands Agents (AWS)
summary: An agent framework with Python and TypeScript SDKs. The Harness is a separate 0.x product. The main repo is now named `strands-agents/harness-sdk`.
categories:
- agent-frameworks
types:
- framework
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache 2.0 ([repo](https://github.com/strands-agents/harness-sdk)).
directory:
  section: implementations
  terms: Apache-2.0
  steward: AWS
  portability: Which agent features depend on the harness?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: agent-frameworks
  research_status: compared
  braindrive_status: candidate
  reason: 'The migration regression counterpart: run the same task on PydanticAI, then Strands, over the same owner folder. Building blocks 1, 2, 3, 5, 6, 7. [repo](https://github.com/strands-agents/harness-sdk)'
  reconsider_when: null
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#strands-agents-aws
- id: ref-1
  url: https://github.com/strands-agents/harness-sdk
- id: ref-2
  url: https://strandsagents.com
- id: comparison
  url: ../comparisons/agent-frameworks.md
---

# Strands Agents (AWS)

<!-- view -->
[agent-frameworks](../categories/agent-frameworks.md) · [Compare options](../comparisons/agent-frameworks.md)

An agent framework with Python and TypeScript SDKs. The Harness is a separate 0.x product. The main repo is now named `strands-agents/harness-sdk`.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Strands Agents (AWS)](../technologies/strands.md) | framework | agent-frameworks | compared | candidate | Unknown |

**agent-frameworks** — The migration regression counterpart: run the same task on PydanticAI, then Strands, over the same owner folder. Building blocks 1, 2, 3, 5, 6, 7. [repo](https://github.com/strands-agents/harness-sdk)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#strands-agents-aws) · [ref-1](https://github.com/strands-agents/harness-sdk) · [ref-2](https://strandsagents.com) · [comparison](../comparisons/agent-frameworks.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache 2.0 ([repo](https://github.com/strands-agents/harness-sdk)).

**Who's behind it.** Amazon Web Services ([site](https://strandsagents.com)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 5
