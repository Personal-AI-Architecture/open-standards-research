---
id: langgraph
name: LangGraph
summary: A graph and checkpoint runtime from the LangChain family for building agents.
categories:
- agent-frameworks
- scheduling-workflows
types:
- framework
- runtime
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: The framework is MIT; the managed platform has separate terms ([repo](https://github.com/langchain-ai/langgraph)).
directory:
  section: implementations
  terms: MIT framework, hosted terms separate
  steward: LangChain
  portability: Can another runtime read the checkpoints?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: agent-frameworks
  research_status: compared
  braindrive_status: watching
  reason: First reserve, for durable branching or editable workflow state. Building blocks 1, 7. [repo](https://github.com/langchain-ai/langgraph)
  reconsider_when: null
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#langgraph
- id: ref-1
  url: https://github.com/langchain-ai/langgraph
- id: comparison
  url: ../comparisons/agent-frameworks.md
---

# LangGraph

<!-- view -->
[agent-frameworks](../categories/agent-frameworks.md) · [scheduling-workflows](../categories/scheduling-workflows.md) · [Compare options](../comparisons/agent-frameworks.md)

A graph and checkpoint runtime from the LangChain family for building agents.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [LangGraph](../technologies/langgraph.md) | framework, runtime | agent-frameworks | compared | watching | Unknown |

**agent-frameworks** — First reserve, for durable branching or editable workflow state. Building blocks 1, 7. [repo](https://github.com/langchain-ai/langgraph)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#langgraph) · [ref-1](https://github.com/langchain-ai/langgraph) · [comparison](../comparisons/agent-frameworks.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** The framework is MIT; the managed platform has separate terms ([repo](https://github.com/langchain-ai/langgraph)).

**Who's behind it.** LangChain, a company. Its repo points to LangSmith, its hosted product for debugging and deployment, which is how it earns money ([repo](https://github.com/langchain-ai/langgraph)).

**Original classification** — 3. If needed · Consider · BrainDrive phases 5
