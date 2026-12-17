---
id: mcp-authorization
name: MCP authorization
summary: The part of the MCP spec that covers how a client signs in to a remote MCP server.
categories:
- tools-connections
- identity-authentication
- permissions-security
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: 'Same as the MCP spec: Apache 2.0 for new contributions, MIT for older ones ([repo](https://github.com/modelcontextprotocol/modelcontextprotocol)).'
directory:
  section: standards
  terms: Apache-2.0 and legacy MIT
  steward: MCP project
  portability: Can the owner reconnect through a new client?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: tools-connections
  research_status: unknown
  braindrive_status: candidate
  reason: 'Sign-in flow for remote MCP servers. Two ways a server can accept a new client such as BrainDrive without review are DCR (dynamic client registration) and CIMD (client ID metadata documents); not every server turns them on, and BrainDrive should support CIMD as a client for Phase 3 sign-in to apps from elsewhere. Phase 2 use: The per-host grant and the Gateway''s access grants. The current spec (2026-07-28) has remote servers publish protected resource metadata (RFC 9728), use OAuth 2.1
    with PKCE, bind each token to one server with resource indicators (RFC 8707), and register hosts with Client ID Metadata Documents. The spec says local stdio servers should not use it, so a per-host grant for a local server is our own design. Building blocks 2, 4, 12.'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-authorization
- id: ref-1
  url: https://github.com/modelcontextprotocol/modelcontextprotocol
---

# MCP authorization

<!-- view -->
[tools-connections](../categories/tools-connections.md) · [identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

The part of the MCP spec that covers how a client signs in to a remote MCP server.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP authorization](../technologies/mcp-authorization.md) | specification | tools-connections | unknown | candidate | Unknown |

**tools-connections** — Sign-in flow for remote MCP servers. Two ways a server can accept a new client such as BrainDrive without review are DCR (dynamic client registration) and CIMD (client ID metadata documents); not every server turns them on, and BrainDrive should support CIMD as a client for Phase 3 sign-in to apps from elsewhere. Phase 2 use: The per-host grant and the Gateway's access grants. The current spec (2026-07-28) has remote servers publish protected resource metadata (RFC 9728), use OAuth 2.1 with PKCE, bind each token to one server with resource indicators (RFC 8707), and register hosts with Client ID Metadata Documents. The spec says local stdio servers should not use it, so a per-host grant for a local server is our own design. Building blocks 2, 4, 12.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-authorization) · [ref-1](https://github.com/modelcontextprotocol/modelcontextprotocol)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Same as the MCP spec: Apache 2.0 for new contributions, MIT for older ones ([repo](https://github.com/modelcontextprotocol/modelcontextprotocol)).

**Who's behind it.** The MCP project, under the Agentic AI Foundation at the Linux Foundation (see MCP above).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 3
