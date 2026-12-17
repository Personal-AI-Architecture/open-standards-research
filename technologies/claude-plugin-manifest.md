---
id: claude-plugin-manifest
name: Claude plugin manifest
summary: A `.claude-plugin/plugin.json` file that lets a plugin folder open in Claude Code. Only `name` is required, and the manifest itself is optional.
categories:
- skills-plugins
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Not confirmed. The plugin reference does not state a license for the format itself ([docs](https://code.claude.com/docs/en/plugins-reference)).
directory:
  section: alternatives
  terms: Vendor format, terms unknown
  steward: Anthropic
  portability: Which manifest fields work in other hosts?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: skills-plugins
  research_status: unknown
  braindrive_status: candidate
  reason: An optional matching manifest so the same Expert package opens in Claude. Building blocks 16, 15.
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#claude-plugin-manifest
- id: ref-1
  url: https://code.claude.com/docs/en/plugins-reference
---

# Claude plugin manifest

<!-- view -->
[skills-plugins](../categories/skills-plugins.md)

A `.claude-plugin/plugin.json` file that lets a plugin folder open in Claude Code. Only `name` is required, and the manifest itself is optional.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Claude plugin manifest](../technologies/claude-plugin-manifest.md) | specification | skills-plugins | unknown | candidate | Unknown |

**skills-plugins** — An optional matching manifest so the same Expert package opens in Claude. Building blocks 16, 15.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#claude-plugin-manifest) · [ref-1](https://code.claude.com/docs/en/plugins-reference)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Not confirmed. The plugin reference does not state a license for the format itself ([docs](https://code.claude.com/docs/en/plugins-reference)).

**Who's behind it.** Anthropic, as part of Claude Code ([docs](https://code.claude.com/docs/en/plugins-reference)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 1
