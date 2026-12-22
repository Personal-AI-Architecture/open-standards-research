---
id: agent-plugins-10
name: Agent Plugins 1.0
summary: 'An open, vendor-neutral package format for Agent Skills and MCP servers: a `plugin.json`, a `skills/` folder and an `mcp.json`. Version 1.0.0 is published; 1.1.0 is a working draft. It covers only skills and MCP servers; distribution, installation, permissions, agents, hooks and credentials are left to each client.'
categories:
- skills-plugins
- discovery-distribution
- governance
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Spec text is CC-BY-4.0 and code is Apache 2.0 ([site](https://agent-plugins.org), [spec](https://agent-plugins.org/specification)).
directory:
  section: standards
  terms: CC BY 4.0 text, Apache-2.0 code
  steward: Community steering committee
  portability: Which plugin features survive a host change?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: skills-plugins
  research_status: unknown
  braindrive_status: unknown
  reason: Gives an Expert one portable folder. BrainDrive-only content goes in an `ai.braindrive/` folder on top. Building blocks 16, 15 (and 2 in Phase 2).
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#agent-plugins-10
- id: ref-1
  url: https://agent-plugins.org
- id: ref-2
  url: https://agent-plugins.org/specification
- id: ref-3
  url: https://github.com/agentplugins/agent-plugins-spec/blob/main/GOVERNANCE.md
- id: ref-4
  url: https://github.com/agentplugins/agent-plugins-spec/blob/main/MAINTAINERS.md
---

# Agent Plugins 1.0

<!-- view -->
[skills-plugins](../categories/skills-plugins.md) · [discovery-distribution](../categories/discovery-distribution.md) · [governance](../categories/governance.md)

An open, vendor-neutral package format for Agent Skills and MCP servers: a `plugin.json`, a `skills/` folder and an `mcp.json`. Version 1.0.0 is published; 1.1.0 is a working draft. It covers only skills and MCP servers; distribution, installation, permissions, agents, hooks and credentials are left to each client.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Agent Plugins 1.0](../technologies/agent-plugins-10.md) | specification | skills-plugins | unknown | unknown | Unknown |

**skills-plugins** — Gives an Expert one portable folder. BrainDrive-only content goes in an `ai.braindrive/` folder on top. Building blocks 16, 15 (and 2 in Phase 2).

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#agent-plugins-10) · [ref-1](https://agent-plugins.org) · [ref-2](https://agent-plugins.org/specification) · [ref-3](https://github.com/agentplugins/agent-plugins-spec/blob/main/GOVERNANCE.md) · [ref-4](https://github.com/agentplugins/agent-plugins-spec/blob/main/MAINTAINERS.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Spec text is CC-BY-4.0 and code is Apache 2.0 ([site](https://agent-plugins.org), [spec](https://agent-plugins.org/specification)).

**Who's behind it.** A community-governed steering committee with core maintainers from Amazon, Cursor, Microsoft, OpenAI and Vercel; the lead maintainer is from Vercel. Not a foundation, and no single vendor may hold a majority of seats. Anthropic is not a maintainer ([governance](https://github.com/agentplugins/agent-plugins-spec/blob/main/GOVERNANCE.md), [maintainers](https://github.com/agentplugins/agent-plugins-spec/blob/main/MAINTAINERS.md), read 2026-11-06).

**Original classification** — 1. Starting with · Build from · BrainDrive phases 1, 2, 5
