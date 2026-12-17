---
id: mcp-tasks-extension
name: MCP Tasks extension
summary: A stable 2026-07-28 MCP extension for durable task handles, progress, cancellation and later result retrieval (per Codex review 2026-11-07). Per the 2026-11-08 guide it is a task handle protocol, not a durable execution engine.
categories:
- scheduling-workflows
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: MCP and Agentic AI Foundation specification licensing (not independently verified) ([spec](https://tasks.extensions.modelcontextprotocol.io/)).
directory:
  section: standards
  terms: Check revision
  steward: MCP project
  portability: Can another client resume tracking a task?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: scheduling-workflows
  research_status: unknown
  braindrive_status: candidate
  reason: Long jobs that outlive one call while Your Agent stays the only caller, with no peer agent calls. Capability negotiation and persistent task storage still need our own work. Building blocks 7, 11. [spec](https://tasks.extensions.modelcontextprotocol.io/)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-tasks-extension
- id: ref-1
  url: https://tasks.extensions.modelcontextprotocol.io/
---

# MCP Tasks extension

<!-- view -->
[scheduling-workflows](../categories/scheduling-workflows.md)

A stable 2026-07-28 MCP extension for durable task handles, progress, cancellation and later result retrieval (per Codex review 2026-11-07). Per the 2026-11-08 guide it is a task handle protocol, not a durable execution engine.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP Tasks extension](../technologies/mcp-tasks-extension.md) | specification | scheduling-workflows | unknown | candidate | Unknown |

**scheduling-workflows** — Long jobs that outlive one call while Your Agent stays the only caller, with no peer agent calls. Capability negotiation and persistent task storage still need our own work. Building blocks 7, 11. [spec](https://tasks.extensions.modelcontextprotocol.io/)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-tasks-extension) · [ref-1](https://tasks.extensions.modelcontextprotocol.io/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** MCP and Agentic AI Foundation specification licensing (not independently verified) ([spec](https://tasks.extensions.modelcontextprotocol.io/)).

**Who's behind it.** The MCP project ([spec](https://tasks.extensions.modelcontextprotocol.io/)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 5
