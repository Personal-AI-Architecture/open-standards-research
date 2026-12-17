---
id: eve
name: Eve
summary: Vercel's filesystem-first agent framework in TypeScript. It is beta, and its docs warn APIs can change before general availability. It runs on Vercel or as a self-hosted Node server.
categories:
- agent-frameworks
types:
- framework
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache 2.0 ([repo](https://github.com/vercel/eve)).
directory:
  section: implementations
  terms: Apache-2.0
  steward: Vercel
  portability: Which runtime services must you replace?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: agent-frameworks
  research_status: compared
  braindrive_status: candidate
  reason: 'The first candidate to evaluate for the Phase 5 specialist, behind the PAA task and tool boundary, covering instructions, tools, skills, approvals, schedules and channels. It does not replace BrainDrive''s main loop: Your Agent stays the manager. The spike validates it. Specialist model calls can go through AI SDK adapters. Building blocks 1, 2, 3, 5, 6, 7, 11, 17, 19. [repo](https://github.com/vercel/eve)'
  reconsider_when: null
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#eve
- id: ref-1
  url: https://github.com/vercel/eve
- id: comparison
  url: ../comparisons/agent-frameworks.md
---

# Eve

<!-- view -->
[agent-frameworks](../categories/agent-frameworks.md) · [Compare options](../comparisons/agent-frameworks.md)

Vercel's filesystem-first agent framework in TypeScript. It is beta, and its docs warn APIs can change before general availability. It runs on Vercel or as a self-hosted Node server.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Eve](../technologies/eve.md) | framework | agent-frameworks | compared | candidate | Unknown |

**agent-frameworks** — The first candidate to evaluate for the Phase 5 specialist, behind the PAA task and tool boundary, covering instructions, tools, skills, approvals, schedules and channels. It does not replace BrainDrive's main loop: Your Agent stays the manager. The spike validates it. Specialist model calls can go through AI SDK adapters. Building blocks 1, 2, 3, 5, 6, 7, 11, 17, 19. [repo](https://github.com/vercel/eve)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#eve) · [ref-1](https://github.com/vercel/eve) · [comparison](../comparisons/agent-frameworks.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache 2.0 ([repo](https://github.com/vercel/eve)).

**Who's behind it.** Vercel ("Made by Vercel" on the repo), which earns from its hosting platform rather than from the code. Dave W notes Vercel has funded open source this way before, in the previous paradigm ([repo](https://github.com/vercel/eve)).

**Original classification** — 2. Leading candidate · Consider (behind the PAA Agent Loop if the spike confirms); first candidate to evaluate · BrainDrive phases 5, 7
