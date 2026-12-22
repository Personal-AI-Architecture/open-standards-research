---
id: agent-skills
name: Agent Skills
summary: 'An open format for skills: a folder with a `SKILL.md` file, instructions and optional scripts. The spec is at agentskills.io, and Strands and Google ADK both load it (ADK support is experimental). It is a published standard that moved to open governance on 2026-11-04.'
categories:
- skills-plugins
- governance
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Code is Apache 2.0 and documentation is CC-BY-4.0 ([repo](https://github.com/agentskills/agentskills)).
directory:
  section: standards
  terms: CC BY 4.0 docs, Apache-2.0 code
  steward: LF Projects, lead maintainers
  portability: Can another agent run the skill and its scripts?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: skills-plugins
  research_status: unknown
  braindrive_status: unknown
  reason: Skills become standard folders inside a plugin, so BrainDrive does not invent its own. Building block 16.
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#agent-skills
- id: ref-1
  url: https://github.com/agentskills/agentskills
- id: ref-2
  url: https://github.com/agentskills/agentskills/blob/main/GOVERNANCE.md
---

# Agent Skills

<!-- view -->
[skills-plugins](../categories/skills-plugins.md) · [governance](../categories/governance.md)

An open format for skills: a folder with a `SKILL.md` file, instructions and optional scripts. The spec is at agentskills.io, and Strands and Google ADK both load it (ADK support is experimental). It is a published standard that moved to open governance on 2026-11-04.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Agent Skills](../technologies/agent-skills.md) | specification | skills-plugins | unknown | unknown | Unknown |

**skills-plugins** — Skills become standard folders inside a plugin, so BrainDrive does not invent its own. Building block 16.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#agent-skills) · [ref-1](https://github.com/agentskills/agentskills) · [ref-2](https://github.com/agentskills/agentskills/blob/main/GOVERNANCE.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Code is Apache 2.0 and documentation is CC-BY-4.0 ([repo](https://github.com/agentskills/agentskills)).

**Who's behind it.** Anthropic first made the format and released it as an open standard. Its governance, adopted 2026-11-04, sets it up as a Series of LF Projects, LLC (a Linux Foundation legal entity), with two lead maintainers ([README](https://github.com/agentskills/agentskills), [governance](https://github.com/agentskills/agentskills/blob/main/GOVERNANCE.md)).

**Original classification** — 1. Starting with · Use as is · BrainDrive phases 1, 5
