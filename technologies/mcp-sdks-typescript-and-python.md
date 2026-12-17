---
id: mcp-sdks-typescript-and-python
name: MCP SDKs (TypeScript and Python)
summary: The official software kits for building MCP servers. Tier 1 SDKs include TypeScript and Python. The latest releases read were TypeScript v2.4.0 (2026-10-23) and Python v2.3.0 (2026-10-02).
categories:
- tools-connections
types:
- library
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: To confirm before use.
- scope: SDK code
  identifier: null
  verification: verified
  note: TypeScript Apache-2.0 and MIT, Python MIT (repository license files checked 2026-12-16).
directory:
  section: implementations
  terms: TypeScript Apache-2.0 and MIT, Python MIT
  steward: MCP project
  portability: Are tool schemas compatible across both SDKs?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: tools-connections
  research_status: unknown
  braindrive_status: candidate
  reason: The base for the Memory-tools server. BrainDrive's first-party Memory MCP service on `dev` is already built on the official SDK, and Phase 2 extends it; no outside server fits better. Building blocks 2, 17. [SDK list](https://modelcontextprotocol.io/docs/sdk)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: python-sdk-license
  url: https://github.com/modelcontextprotocol/python-sdk/blob/main/LICENSE
  accessed: '2026-12-16'
- id: typescript-sdk-license
  url: https://github.com/modelcontextprotocol/typescript-sdk/blob/main/LICENSE
  accessed: '2026-12-16'
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-sdks-typescript-and-python
- id: ref-1
  url: https://modelcontextprotocol.io/docs/sdk
- id: ref-2
  url: https://github.com/modelcontextprotocol/typescript-sdk
- id: ref-3
  url: https://github.com/modelcontextprotocol/python-sdk
---

# MCP SDKs (TypeScript and Python)

<!-- view -->
[tools-connections](../categories/tools-connections.md)

The official software kits for building MCP servers. Tier 1 SDKs include TypeScript and Python. The latest releases read were TypeScript v2.4.0 (2026-10-23) and Python v2.3.0 (2026-10-02).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP SDKs (TypeScript and Python)](../technologies/mcp-sdks-typescript-and-python.md) | library | tools-connections | unknown | candidate | Unknown |

**tools-connections** — The base for the Memory-tools server. BrainDrive's first-party Memory MCP service on `dev` is already built on the official SDK, and Phase 2 extends it; no outside server fits better. Building blocks 2, 17. [SDK list](https://modelcontextprotocol.io/docs/sdk)

Sources — [python-sdk-license](https://github.com/modelcontextprotocol/python-sdk/blob/main/LICENSE) · [typescript-sdk-license](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/LICENSE) · [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-sdks-typescript-and-python) · [ref-1](https://modelcontextprotocol.io/docs/sdk) · [ref-2](https://github.com/modelcontextprotocol/typescript-sdk) · [ref-3](https://github.com/modelcontextprotocol/python-sdk)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** To confirm before use.

**Who's behind it.** The MCP project ([TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk), [Python SDK](https://github.com/modelcontextprotocol/python-sdk)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
