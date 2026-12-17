---
id: tailscale-remote-access
name: Tailscale remote access
summary: 'A private network tool. It shipped in BrainDrive in July 2026 (PR #254).'
categories:
- hosting-deployment
types:
- commercial-service
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Proprietary service. The daemon and CLI are open source under BSD-3-Clause; some GUI apps are not open source, and the coordination server is not confirmed ([repo](https://github.com/tailscale/tailscale)).
directory:
  section: alternatives
  terms: Proprietary service, BSD clients in part
  steward: Tailscale
  portability: Can you replace the coordination service?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: hosting-deployment
  research_status: unknown
  braindrive_status: unknown
  reason: 'Reach your own BrainDrive from anywhere before any hosting exists. Building blocks 13, 12. Phase 2 use: Tailscale Funnel could make the Gateway reachable from the internet, but it is in beta and has limits: only `*.ts.net` names, ports 443, 8443 and 10000, TLS only, fixed bandwidth limits that cannot be changed, and a `funnel` setting in the policy… [source ends here]'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#tailscale-remote-access
- id: ref-1
  url: https://github.com/tailscale/tailscale
- id: ref-2
  url: https://tailscale.com/pricing
---

# Tailscale remote access

<!-- view -->
[hosting-deployment](../categories/hosting-deployment.md)

A private network tool. It shipped in BrainDrive in July 2026 (PR #254).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Tailscale remote access](../technologies/tailscale-remote-access.md) | commercial-service | hosting-deployment | unknown | unknown | Unknown |

**hosting-deployment** — Reach your own BrainDrive from anywhere before any hosting exists. Building blocks 13, 12. Phase 2 use: Tailscale Funnel could make the Gateway reachable from the internet, but it is in beta and has limits: only `*.ts.net` names, ports 443, 8443 and 10000, TLS only, fixed bandwidth limits that cannot be changed, and a `funnel` setting in the policy… [source ends here]

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#tailscale-remote-access) · [ref-1](https://github.com/tailscale/tailscale) · [ref-2](https://tailscale.com/pricing)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Proprietary service. The daemon and CLI are open source under BSD-3-Clause; some GUI apps are not open source, and the coordination server is not confirmed ([repo](https://github.com/tailscale/tailscale)).

**Who's behind it.** Tailscale, a company. It earns money from per-user paid plans, with a free Personal plan ([pricing](https://tailscale.com/pricing)).

**Original classification** — 1. Starting with · Use as is · BrainDrive phases 4
