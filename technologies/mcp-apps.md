---
id: mcp-apps
name: MCP Apps
summary: An MCP extension for interactive UI from a tool. Its latest spec in the repo is dated 2026-01-26. The repo also ships the `@modelcontextprotocol/ext-apps` SDK, starter templates (React, Vue, Svelte, Preact, Solid, plain JavaScript) and a `create-mcp-app` scaffolder.
categories:
- interactive-apps
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: 'Same transition as MCP: new contributions Apache 2.0, older ones still MIT, so check the exact revision ([repo](https://github.com/modelcontextprotocol/ext-apps)).'
directory:
  section: standards
  terms: Apache-2.0 and legacy MIT
  steward: MCP project
  portability: Can another host render the same app safely?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: interactive-apps
  research_status: unknown
  braindrive_status: unknown
  reason: 'The portable app-experience foundation: the same app can run in compatible hosts without a rebuild. It carries the app (screen and tools), not the place it runs and not the host''s intelligence, so the host must supply a model and differences are recorded. Its SDK and templates are how apps with their own code are written. The two-host test is the 2a exit gate: the Goals and Plan board in BrainDrive and Claude Desktop (local, added by manual config, no Gateway). Cloud hosts need the Gateway,
    a separate line, reached by a secure tunnel or hosted path (no tunnel product is chosen). Claude Desktop reaches a local MCP server through a desktop extension (an `.mcpb` bundle, maker and license to confirm) or a manual `claude_desktop_config.json` entry; Anthropic''s pages disagree on whether the extension directory is deprecated, so the 2b setup guide re-checks it. An app the owner already uses elsewhere (an app from elsewhere, Phase 3) can be connected by its address. 2a blocks every outside
    address; declared-address approval arrives in Phase 3, with apps from elsewhere. Building blocks 2, 17, 19. [repo](https://github.com/modelcontextprotocol/ext-apps)'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-apps
- id: ref-1
  url: https://github.com/modelcontextprotocol/ext-apps
---

# MCP Apps

<!-- view -->
[interactive-apps](../categories/interactive-apps.md)

An MCP extension for interactive UI from a tool. Its latest spec in the repo is dated 2026-01-26. The repo also ships the `@modelcontextprotocol/ext-apps` SDK, starter templates (React, Vue, Svelte, Preact, Solid, plain JavaScript) and a `create-mcp-app` scaffolder.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP Apps](../technologies/mcp-apps.md) | specification | interactive-apps | unknown | unknown | Unknown |

**interactive-apps** — The portable app-experience foundation: the same app can run in compatible hosts without a rebuild. It carries the app (screen and tools), not the place it runs and not the host's intelligence, so the host must supply a model and differences are recorded. Its SDK and templates are how apps with their own code are written. The two-host test is the 2a exit gate: the Goals and Plan board in BrainDrive and Claude Desktop (local, added by manual config, no Gateway). Cloud hosts need the Gateway, a separate line, reached by a secure tunnel or hosted path (no tunnel product is chosen). Claude Desktop reaches a local MCP server through a desktop extension (an `.mcpb` bundle, maker and license to confirm) or a manual `claude_desktop_config.json` entry; Anthropic's pages disagree on whether the extension directory is deprecated, so the 2b setup guide re-checks it. An app the owner already uses elsewhere (an app from elsewhere, Phase 3) can be connected by its address. 2a blocks every outside address; declared-address approval arrives in Phase 3, with apps from elsewhere. Building blocks 2, 17, 19. [repo](https://github.com/modelcontextprotocol/ext-apps)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#mcp-apps) · [ref-1](https://github.com/modelcontextprotocol/ext-apps)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Same transition as MCP: new contributions Apache 2.0, older ones still MIT, so check the exact revision ([repo](https://github.com/modelcontextprotocol/ext-apps)).

**Who's behind it.** The MCP project, an official part of Model Context Protocol (see MCP above) ([repo](https://github.com/modelcontextprotocol/ext-apps)).

**Original classification** — 1. Starting with · Build from · BrainDrive phases 2, 3
