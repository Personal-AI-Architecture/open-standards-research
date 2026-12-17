---
id: ibm-contextforge
name: IBM ContextForge
summary: An open-source MCP gateway platform with JWT, basic and SSO sign-in, rate limits, role-based access and a log viewer. It is heavy. Tool-level filtering is not confirmed.
categories:
- tools-connections
types:
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache-2.0.
directory:
  section: implementations
  terms: Apache-2.0
  steward: IBM
  portability: Can you export gateway rules and tool registrations?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: tools-connections
  research_status: unknown
  braindrive_status: watching
  reason: A heavy option for the internet-facing Gateway, only if agentgateway and Docker MCP Gateway do not fit. Building blocks 12, 13. [repo](https://github.com/IBM/mcp-context-forge)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#ibm-contextforge
- id: ref-1
  url: https://github.com/IBM/mcp-context-forge
---

# IBM ContextForge

<!-- view -->
[tools-connections](../categories/tools-connections.md)

An open-source MCP gateway platform with JWT, basic and SSO sign-in, rate limits, role-based access and a log viewer. It is heavy. Tool-level filtering is not confirmed.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [IBM ContextForge](../technologies/ibm-contextforge.md) | software | tools-connections | unknown | watching | Unknown |

**tools-connections** — A heavy option for the internet-facing Gateway, only if agentgateway and Docker MCP Gateway do not fit. Building blocks 12, 13. [repo](https://github.com/IBM/mcp-context-forge)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#ibm-contextforge) · [ref-1](https://github.com/IBM/mcp-context-forge)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache-2.0.

**Who's behind it.** IBM ([repo](https://github.com/IBM/mcp-context-forge)).

**Original classification** — 3. If needed · Consider · BrainDrive phases 2
