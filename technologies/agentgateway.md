---
id: agentgateway
name: agentgateway
summary: An open-source gateway for MCP. It handles OAuth and JWT sign-in, tool-level rules written in CEL, per-target policies and OpenTelemetry. Rate limiting is not confirmed on the MCP docs page. The release version was not confirmed.
categories:
- tools-connections
types:
- tool
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache-2.0 ([repo](https://github.com/agentgateway/agentgateway)).
directory:
  section: implementations
  terms: Apache-2.0
  steward: Linux Foundation
  portability: Can a replacement gateway enforce the same policies?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: tools-connections
  research_status: unknown
  braindrive_status: candidate
  reason: A candidate for the internet-facing Gateway. It could supply sign-in, tool filtering and telemetry, at the cost of a second process in front of the server. Per-host rules need it to tell hosts apart by token or client ID. To evaluate before building. Building blocks 12, 13. [docs](https://agentgateway.dev/docs/standalone/latest/mcp/)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#agentgateway
- id: ref-1
  url: https://agentgateway.dev/docs/standalone/latest/mcp/
- id: ref-2
  url: https://github.com/agentgateway/agentgateway
---

# agentgateway

<!-- view -->
[tools-connections](../categories/tools-connections.md)

An open-source gateway for MCP. It handles OAuth and JWT sign-in, tool-level rules written in CEL, per-target policies and OpenTelemetry. Rate limiting is not confirmed on the MCP docs page. The release version was not confirmed.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [agentgateway](../technologies/agentgateway.md) | tool | tools-connections | unknown | candidate | Unknown |

**tools-connections** — A candidate for the internet-facing Gateway. It could supply sign-in, tool filtering and telemetry, at the cost of a second process in front of the server. Per-host rules need it to tell hosts apart by token or client ID. To evaluate before building. Building blocks 12, 13. [docs](https://agentgateway.dev/docs/standalone/latest/mcp/)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#agentgateway) · [ref-1](https://agentgateway.dev/docs/standalone/latest/mcp/) · [ref-2](https://github.com/agentgateway/agentgateway)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache-2.0 ([repo](https://github.com/agentgateway/agentgateway)).

**Who's behind it.** A Linux Foundation project ([repo](https://github.com/agentgateway/agentgateway)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
