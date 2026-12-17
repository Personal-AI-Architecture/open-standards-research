---
id: vercel-sandbox
name: Vercel Sandbox
summary: Vercel's isolated Linux microVMs on Firecracker. The open repo is the SDK and CLI only, and the Firecracker backend is Vercel-managed. Not a self-hostable control plane.
categories:
- sandboxes-execution
- hosting-deployment
types:
- commercial-service
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: The SDK and CLI repo is Apache 2.0; the hosted sandbox is a proprietary service ([repo](https://github.com/vercel/sandbox)).
directory:
  section: alternatives
  terms: Proprietary service, Apache-2.0 SDK
  steward: Vercel
  portability: Can the same workload run on a different sandbox?
self_hostable: 'no'
last_reviewed: null
use_cases:
- id: sandboxes-execution
  research_status: unknown
  braindrive_status: candidate
  reason: Safe place to run generated code, and a managed option for packaged apps with code of their own. Screen-only apps and apps from elsewhere do not need it. Building block 3. [repo](https://github.com/vercel/sandbox)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-sandbox
- id: ref-1
  url: https://github.com/vercel/sandbox
---

# Vercel Sandbox

<!-- view -->
[sandboxes-execution](../categories/sandboxes-execution.md) · [hosting-deployment](../categories/hosting-deployment.md)

Vercel's isolated Linux microVMs on Firecracker. The open repo is the SDK and CLI only, and the Firecracker backend is Vercel-managed. Not a self-hostable control plane.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Vercel Sandbox](../technologies/vercel-sandbox.md) | commercial-service | sandboxes-execution | unknown | candidate | Unknown |

**sandboxes-execution** — Safe place to run generated code, and a managed option for packaged apps with code of their own. Screen-only apps and apps from elsewhere do not need it. Building block 3. [repo](https://github.com/vercel/sandbox)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-sandbox) · [ref-1](https://github.com/vercel/sandbox)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** The SDK and CLI repo is Apache 2.0; the hosted sandbox is a proprietary service ([repo](https://github.com/vercel/sandbox)).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/sandbox)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2, 5
