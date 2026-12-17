---
id: docker-mcp-gateway
name: Docker MCP Gateway
summary: An open-source gateway that runs MCP servers as containers behind one endpoint, with per-profile tool lists and call tracing. Rate limiting and audit are not confirmed.
categories:
- tools-connections
types:
- tool
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: MIT ([repo](https://github.com/docker/mcp-gateway)).
directory:
  section: implementations
  terms: MIT
  steward: Docker
  portability: Can server profiles move to another gateway?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: tools-connections
  research_status: unknown
  braindrive_status: candidate
  reason: A candidate for the internet-facing Gateway. It is built around containers, which adds weight for a single-owner install. To evaluate before building. Building blocks 12, 13. [repo](https://github.com/docker/mcp-gateway)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#docker-mcp-gateway
- id: ref-1
  url: https://github.com/docker/mcp-gateway
---

# Docker MCP Gateway

<!-- view -->
[tools-connections](../categories/tools-connections.md)

An open-source gateway that runs MCP servers as containers behind one endpoint, with per-profile tool lists and call tracing. Rate limiting and audit are not confirmed.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Docker MCP Gateway](../technologies/docker-mcp-gateway.md) | tool | tools-connections | unknown | candidate | Unknown |

**tools-connections** — A candidate for the internet-facing Gateway. It is built around containers, which adds weight for a single-owner install. To evaluate before building. Building blocks 12, 13. [repo](https://github.com/docker/mcp-gateway)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#docker-mcp-gateway) · [ref-1](https://github.com/docker/mcp-gateway)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** MIT ([repo](https://github.com/docker/mcp-gateway)).

**Who's behind it.** Docker ([repo](https://github.com/docker/mcp-gateway)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
