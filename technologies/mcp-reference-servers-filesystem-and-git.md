---
id: mcp-reference-servers-filesystem-and-git
name: MCP reference servers (Filesystem and Git)
summary: Two official example servers. Filesystem reads, lists, searches by file name, writes and edits files, with allowed folders, a `--read-only` flag and an edit preview (`dryRun`). Git has 14 tools such as status, diff, commit and log. Neither has per-file restore, and Filesystem has no content search.
categories:
- memory-storage
- tools-connections
types:
- tool
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache-2.0 for new code, MIT for older code ([repo](https://github.com/modelcontextprotocol/servers)).
directory:
  section: implementations
  terms: Apache-2.0 and legacy MIT
  steward: MCP steering group
  portability: Can you preserve file access limits on a new host?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: memory-storage
  research_status: unknown
  braindrive_status: candidate
  reason: 'Tool shapes to borrow for the Memory-tools server: folder limits, edit with preview, read-only mode and history tools. We copy the design, not the servers. Building blocks 2, 17. [repo](https://github.com/modelcontextprotocol/servers)'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-reference-servers-filesystem-and-git
- id: ref-1
  url: https://github.com/modelcontextprotocol/servers
---

# MCP reference servers (Filesystem and Git)

<!-- view -->
[memory-storage](../categories/memory-storage.md) · [tools-connections](../categories/tools-connections.md)

Two official example servers. Filesystem reads, lists, searches by file name, writes and edits files, with allowed folders, a `--read-only` flag and an edit preview (`dryRun`). Git has 14 tools such as status, diff, commit and log. Neither has per-file restore, and Filesystem has no content search.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP reference servers (Filesystem and Git)](../technologies/mcp-reference-servers-filesystem-and-git.md) | tool | memory-storage | unknown | candidate | Unknown |

**memory-storage** — Tool shapes to borrow for the Memory-tools server: folder limits, edit with preview, read-only mode and history tools. We copy the design, not the servers. Building blocks 2, 17. [repo](https://github.com/modelcontextprotocol/servers)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-reference-servers-filesystem-and-git) · [ref-1](https://github.com/modelcontextprotocol/servers)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache-2.0 for new code, MIT for older code ([repo](https://github.com/modelcontextprotocol/servers)).

**Who's behind it.** The MCP steering group ([repo](https://github.com/modelcontextprotocol/servers)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
