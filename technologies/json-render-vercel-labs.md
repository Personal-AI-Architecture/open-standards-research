---
id: json-render-vercel-labs
name: json-render (Vercel Labs)
summary: 'A generative UI library: developers define approved parts and actions with Zod, and the model outputs JSON limited to them, streamed and drawn by a renderer. Checked 2026-11-09: version 0.22.0 (2026-11-04, pre-1.0, moving fast); about 19.5k stars. Renderers for React, Vue, Svelte, Solid and React Native, plus PDF, email, image and chat-card outputs. The shadcn/ui preset has 36 parts, including Card, Stack, Grid, Tabs, Accordion, Dialog, Drawer, Table, Badge, Alert, Progress and the usual
  inputs (Input, Textarea, Select, Checkbox, Radio, Switch, Slider); no chart, board, calendar or date picker, rich text editor or diff view. Data binds to state by JSON Pointer, with two-way binding for inputs; actions are declared in the catalog and handled in the host. A `@json-render/mcp` package is described as MCP Apps integration for Claude, ChatGPT, Cursor and VS Code (details unverified) ([repo](https://github.com/vercel-labs/json-render), [shadcn preset](https://github.com/vercel-labs/json-render/tree/main/packages/shadcn),
  [data binding](https://json-render.dev/docs/data-binding)).'
categories:
- interactive-apps
types:
- library
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache 2.0 (confirmed 2026-11-09).
directory:
  section: implementations
  terms: Apache-2.0
  steward: Vercel Labs
  portability: Which components must another host implement?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: interactive-apps
  research_status: unknown
  braindrive_status: candidate
  reason: An optional rendering choice that can be bundled inside a portable MCP App; it does not replace MCP Apps. The alternative to A2UI for screen-only apps, tested with the same app; we may use one, both or neither, to evaluate before 2b is sized. Built for one app's own catalog rather than across agents. Building block 17. [InfoQ write-up](https://infoq.com/news/2026/03/vercel-json-render)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#json-render-vercel-labs
- id: ref-1
  url: https://github.com/vercel-labs/json-render
- id: ref-2
  url: https://github.com/vercel-labs/json-render/tree/main/packages/shadcn
- id: ref-3
  url: https://json-render.dev/docs/data-binding
- id: ref-4
  url: https://infoq.com/news/2026/03/vercel-json-render
---

# json-render (Vercel Labs)

<!-- view -->
[interactive-apps](../categories/interactive-apps.md)

A generative UI library: developers define approved parts and actions with Zod, and the model outputs JSON limited to them, streamed and drawn by a renderer. Checked 2026-11-09: version 0.22.0 (2026-11-04, pre-1.0, moving fast); about 19.5k stars. Renderers for React, Vue, Svelte, Solid and React Native, plus PDF, email, image and chat-card outputs. The shadcn/ui preset has 36 parts, including Card, Stack, Grid, Tabs, Accordion, Dialog, Drawer, Table, Badge, Alert, Progress and the usual inputs (Input, Textarea, Select, Checkbox, Radio, Switch, Slider); no chart, board, calendar or date picker, rich text editor or diff view. Data binds to state by JSON Pointer, with two-way binding for inputs; actions are declared in the catalog and handled in the host. A `@json-render/mcp` package is described as MCP Apps integration for Claude, ChatGPT, Cursor and VS Code (details unverified) ([repo](https://github.com/vercel-labs/json-render), [shadcn preset](https://github.com/vercel-labs/json-render/tree/main/packages/shadcn), [data binding](https://json-render.dev/docs/data-binding)).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [json-render (Vercel Labs)](../technologies/json-render-vercel-labs.md) | library | interactive-apps | unknown | candidate | Unknown |

**interactive-apps** — An optional rendering choice that can be bundled inside a portable MCP App; it does not replace MCP Apps. The alternative to A2UI for screen-only apps, tested with the same app; we may use one, both or neither, to evaluate before 2b is sized. Built for one app's own catalog rather than across agents. Building block 17. [InfoQ write-up](https://infoq.com/news/2026/03/vercel-json-render)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#json-render-vercel-labs) · [ref-1](https://github.com/vercel-labs/json-render) · [ref-2](https://github.com/vercel-labs/json-render/tree/main/packages/shadcn) · [ref-3](https://json-render.dev/docs/data-binding) · [ref-4](https://infoq.com/news/2026/03/vercel-json-render)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache 2.0 (confirmed 2026-11-09).

**Who's behind it.** Vercel Labs, Vercel's open-source arm, funded by Vercel's hosting business.

**Original classification** — 2. Leading candidate · Consider (optional, bundled inside an MCP App; not a substitute) · BrainDrive phases 2
