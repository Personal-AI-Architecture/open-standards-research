---
id: mcp-registry-and-tool-listing-standards
name: MCP Registry and tool listing standards
summary: The official registry for MCP servers, plus the other open formats for listing tools. The registry launched in preview in September 2025 and its API has been frozen at v0.1.
categories:
- discovery-distribution
types:
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: 'MCP Registry: the same Apache 2.0 and MIT transition as MCP ([repo](https://github.com/modelcontextprotocol/registry)). The other listing standards: not confirmed, since the entry does not name them.'
directory:
  section: implementations
  terms: Registry Apache-2.0 and legacy MIT
  steward: MCP project
  portability: Can another registry serve the same listings?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: discovery-distribution
  research_status: unknown
  braindrive_status: candidate
  reason: 'What a store needs for discovery already exists. Phase 2 note: the registry is in preview, proves who owns a namespace, hands code scanning to npm, PyPI and Docker Hub, and does no signing or checksums itself. It lists public servers only, so it does not check a screen''s integrity. Building blocks 15, 2.'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-registry-and-tool-listing-standards
- id: ref-1
  url: https://github.com/modelcontextprotocol/registry
---

# MCP Registry and tool listing standards

<!-- view -->
[discovery-distribution](../categories/discovery-distribution.md)

The official registry for MCP servers, plus the other open formats for listing tools. The registry launched in preview in September 2025 and its API has been frozen at v0.1.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP Registry and tool listing standards](../technologies/mcp-registry-and-tool-listing-standards.md) | software | discovery-distribution | unknown | candidate | Unknown |

**discovery-distribution** — What a store needs for discovery already exists. Phase 2 note: the registry is in preview, proves who owns a namespace, hands code scanning to npm, PyPI and Docker Hub, and does no signing or checksums itself. It lists public servers only, so it does not check a screen's integrity. Building blocks 15, 2.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-registry-and-tool-listing-standards) · [ref-1](https://github.com/modelcontextprotocol/registry)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** MCP Registry: the same Apache 2.0 and MIT transition as MCP ([repo](https://github.com/modelcontextprotocol/registry)). The other listing standards: not confirmed, since the entry does not name them.

**Who's behind it.** MCP Registry: the Model Context Protocol project, a community-driven registry ([repo](https://github.com/modelcontextprotocol/registry)). The other listing standards: not confirmed.

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2, 3
