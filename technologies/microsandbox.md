---
id: microsandbox
name: microsandbox
summary: A microVM sandbox (8k stars) that Eve supports for self-hosting. It needs KVM, so a dedicated server is safe and a cloud VPS is unverified. The cloud service is in private beta at $49 to $299 a month.
categories:
- sandboxes-execution
- hosting-deployment
types:
- runtime
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache 2.0 ([repo](https://github.com/superradcompany/microsandbox)). The cloud service is a paid proprietary service.
directory:
  section: implementations
  terms: Apache-2.0 runtime, cloud separate
  steward: Super Rad Company
  portability: Does the new server support KVM?
self_hostable: 'yes'
last_reviewed: null
use_cases:
- id: sandboxes-execution
  research_status: unknown
  braindrive_status: candidate
  reason: A self-host sandbox for per-session isolation, and a self-hosted option for packaged apps with code of their own. Screen-only apps and apps from elsewhere do not need it. Building block 3. [repo](https://github.com/superradcompany/microsandbox)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#microsandbox
- id: ref-1
  url: https://github.com/superradcompany/microsandbox
---

# microsandbox

<!-- view -->
[sandboxes-execution](../categories/sandboxes-execution.md) · [hosting-deployment](../categories/hosting-deployment.md)

A microVM sandbox (8k stars) that Eve supports for self-hosting. It needs KVM, so a dedicated server is safe and a cloud VPS is unverified. The cloud service is in private beta at $49 to $299 a month.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [microsandbox](../technologies/microsandbox.md) | runtime | sandboxes-execution | unknown | candidate | Unknown |

**sandboxes-execution** — A self-host sandbox for per-session isolation, and a self-hosted option for packaged apps with code of their own. Screen-only apps and apps from elsewhere do not need it. Building block 3. [repo](https://github.com/superradcompany/microsandbox)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#microsandbox) · [ref-1](https://github.com/superradcompany/microsandbox)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache 2.0 ([repo](https://github.com/superradcompany/microsandbox)). The cloud service is a paid proprietary service.

**Who's behind it.** Super Rad Company ([repo](https://github.com/superradcompany/microsandbox)). Its cloud service is how it charges, per the pricing in this entry.

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2, 5
