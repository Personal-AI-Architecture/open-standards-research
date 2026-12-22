---
id: ai-sdk-ui-vercel
name: AI SDK UI (Vercel)
summary: The chat and streaming UI part of Vercel's AI SDK.
categories:
- interactive-apps
types:
- library
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache 2.0, as part of the AI SDK repo ([repo](https://github.com/vercel/ai), read 2026-11-09).
directory:
  section: implementations
  terms: Apache-2.0
  steward: Vercel
  portability: Can the UI consume another backend’s stream?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: interactive-apps
  research_status: unknown
  braindrive_status: candidate
  reason: Optional for BrainDrive's own chat. Per the 2026-11-08 guide, using it only in the host's chat improves BrainDrive but is not app portability, because those screens do not travel with the owner. Building block 17. [repo](https://github.com/vercel/ai)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#ai-sdk-ui-vercel
- id: ref-1
  url: https://github.com/vercel/ai
---

# AI SDK UI (Vercel)

<!-- view -->
[interactive-apps](../categories/interactive-apps.md)

The chat and streaming UI part of Vercel's AI SDK.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [AI SDK UI (Vercel)](../technologies/ai-sdk-ui-vercel.md) | library | interactive-apps | unknown | candidate | Unknown |

**interactive-apps** — Optional for BrainDrive's own chat. Per the 2026-11-08 guide, using it only in the host's chat improves BrainDrive but is not app portability, because those screens do not travel with the owner. Building block 17. [repo](https://github.com/vercel/ai)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#ai-sdk-ui-vercel) · [ref-1](https://github.com/vercel/ai)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache 2.0, as part of the AI SDK repo ([repo](https://github.com/vercel/ai), read 2026-11-09).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/ai)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
