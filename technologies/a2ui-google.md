---
id: a2ui-google
name: A2UI (Google)
summary: 'An open standard for agents to describe screens as JSON built only from a catalog of approved parts that the host keeps and draws itself, so nothing generated runs as code. Built for models to generate a piece at a time. Checked 2026-11-09: spec v1.0 is current (updated 2026-06-08); SDKs are pre-1.0 (a2ui-core 0.5.0); published renderers for Lit, Angular and React, with Flutter and SwiftUI listed but not yet published; about 17k stars, very active. The basic catalog has 17 parts (Row, Column,
  List, Text, Image, Icon, Video, Divider, Button, TextField, CheckBox, Slider, DateTimeInput, ChoicePicker, Card, Modal, Tabs), with custom catalogs as the extension path; no table, chart, form container, board, rich text editor or diff view. Data binds by JSON Pointer; actions either send an event to the agent or run a catalog function on the renderer. Its MCP Apps guide renders A2UI inside an MCP App, with clicks forwarded to the server as tool calls (the sample uses the older v0.8 messages) ([components](https://a2ui.org/reference/components/),
  [v1.0 spec](https://a2ui.org/specification/v1.0-a2ui/), [MCP Apps guide](https://a2ui.org/guides/a2ui-in-mcp-apps)).'
categories:
- interactive-apps
types:
- specification
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache-2.0 (confirmed 2026-11-09). Spec v1.0; SDKs pre-1.0.
directory:
  section: standards
  terms: Apache-2.0
  steward: A2UI project
  portability: Which components can both hosts render?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: interactive-apps
  research_status: unknown
  braindrive_status: candidate
  reason: 'An optional screen-generation choice that can be bundled inside a portable MCP App ([A2UI guide](https://a2ui.org/guides/a2ui-in-mcp-apps/)). It does not replace MCP Apps. We may use one, both or neither; to evaluate before 2b is sized. It keeps its role for screen-only apps built without code in 2b: the package carries the description plus a standard screen, and BrainDrive supplies the approved parts and the registered Memory-tools server. Building block 17. [repo](https://github.com/a2ui-project/a2ui),
    [CopilotKit integration](https://docs.copilotkit.ai/adk/generative-ui/a2ui)'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#a2ui-google
- id: ref-1
  url: https://a2ui.org/reference/components/
- id: ref-2
  url: https://a2ui.org/specification/v1.0-a2ui/
- id: ref-3
  url: https://a2ui.org/guides/a2ui-in-mcp-apps
- id: ref-4
  url: https://a2ui.org/guides/a2ui-in-mcp-apps/
- id: ref-5
  url: https://github.com/a2ui-project/a2ui
- id: ref-6
  url: https://docs.copilotkit.ai/adk/generative-ui/a2ui
---

# A2UI (Google)

<!-- view -->
[interactive-apps](../categories/interactive-apps.md)

An open standard for agents to describe screens as JSON built only from a catalog of approved parts that the host keeps and draws itself, so nothing generated runs as code. Built for models to generate a piece at a time. Checked 2026-11-09: spec v1.0 is current (updated 2026-06-08); SDKs are pre-1.0 (a2ui-core 0.5.0); published renderers for Lit, Angular and React, with Flutter and SwiftUI listed but not yet published; about 17k stars, very active. The basic catalog has 17 parts (Row, Column, List, Text, Image, Icon, Video, Divider, Button, TextField, CheckBox, Slider, DateTimeInput, ChoicePicker, Card, Modal, Tabs), with custom catalogs as the extension path; no table, chart, form container, board, rich text editor or diff view. Data binds by JSON Pointer; actions either send an event to the agent or run a catalog function on the renderer. Its MCP Apps guide renders A2UI inside an MCP App, with clicks forwarded to the server as tool calls (the sample uses the older v0.8 messages) ([components](https://a2ui.org/reference/components/), [v1.0 spec](https://a2ui.org/specification/v1.0-a2ui/), [MCP Apps guide](https://a2ui.org/guides/a2ui-in-mcp-apps)).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [A2UI (Google)](../technologies/a2ui-google.md) | specification | interactive-apps | unknown | candidate | Unknown |

**interactive-apps** — An optional screen-generation choice that can be bundled inside a portable MCP App ([A2UI guide](https://a2ui.org/guides/a2ui-in-mcp-apps/)). It does not replace MCP Apps. We may use one, both or neither; to evaluate before 2b is sized. It keeps its role for screen-only apps built without code in 2b: the package carries the description plus a standard screen, and BrainDrive supplies the approved parts and the registered Memory-tools server. Building block 17. [repo](https://github.com/a2ui-project/a2ui), [CopilotKit integration](https://docs.copilotkit.ai/adk/generative-ui/a2ui)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#a2ui-google) · [ref-1](https://a2ui.org/reference/components/) · [ref-2](https://a2ui.org/specification/v1.0-a2ui/) · [ref-3](https://a2ui.org/guides/a2ui-in-mcp-apps) · [ref-4](https://a2ui.org/guides/a2ui-in-mcp-apps/) · [ref-5](https://github.com/a2ui-project/a2ui) · [ref-6](https://docs.copilotkit.ai/adk/generative-ui/a2ui)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache-2.0 (confirmed 2026-11-09). Spec v1.0; SDKs pre-1.0.

**Who's behind it.** Google, now in the a2ui-project organization on GitHub, with CopilotKit as a launch partner; Flutter's GenUI SDK uses it ([repo](https://github.com/a2ui-project/a2ui)).

**Original classification** — 2. Leading candidate · Consider (optional, bundled inside an MCP App; not a substitute) · BrainDrive phases 2
