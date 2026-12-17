---
id: pydanticai
name: PydanticAI
summary: A Python-only agent framework. It ships almost daily, and V2 came nine months after V1.
categories:
- agent-frameworks
types:
- framework
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: MIT ([repo](https://github.com/pydantic/pydantic-ai)).
directory:
  section: implementations
  terms: MIT
  steward: Pydantic
  portability: Can the same tool definitions work in another runtime?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: agent-frameworks
  research_status: compared
  braindrive_status: candidate
  reason: An alternative to Eve (the first specialist candidate to validate). The ChatGPT review ranked PydanticAI first, and it passed 27 of 29 checks on Oct 10, the two failures being the shared permission defect. Building blocks 1, 2, 3, 5, 6, 7, 9, 18. [repo](https://github.com/pydantic/pydantic-ai)
  reconsider_when: null
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#pydanticai
- id: ref-1
  url: https://github.com/pydantic/pydantic-ai
- id: comparison
  url: ../comparisons/agent-frameworks.md
---

# PydanticAI

<!-- view -->
[agent-frameworks](../categories/agent-frameworks.md) · [Compare options](../comparisons/agent-frameworks.md)

A Python-only agent framework. It ships almost daily, and V2 came nine months after V1.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [PydanticAI](../technologies/pydanticai.md) | framework | agent-frameworks | compared | candidate | Unknown |

**agent-frameworks** — An alternative to Eve (the first specialist candidate to validate). The ChatGPT review ranked PydanticAI first, and it passed 27 of 29 checks on Oct 10, the two failures being the shared permission defect. Building blocks 1, 2, 3, 5, 6, 7, 9, 18. [repo](https://github.com/pydantic/pydantic-ai)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#pydanticai) · [ref-1](https://github.com/pydantic/pydantic-ai) · [comparison](../comparisons/agent-frameworks.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** MIT ([repo](https://github.com/pydantic/pydantic-ai)).

**Who's behind it.** Pydantic, a small venture-backed company (about $17.2M raised, Sequoia led both rounds, per the). It earns money from Logfire, a hosted observability product, not from the code, so it needs PydanticAI popular and easy to run; Logfire sends nothing unless installed. The risks are one small company and release churn (Harness is still 0.x).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 5
