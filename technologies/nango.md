---
id: nango
name: Nango
summary: A connection manager for OAuth and API keys. Free self-hosting has fewer features than Nango Cloud.
categories:
- tools-connections
- identity-authentication
types:
- commercial-service
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Elastic License 2.0, which bars offering a hosted service built on much of its function. Gated on a license review for hosting ([repo](https://github.com/NangoHQ/nango)). Nango Cloud is a paid service.
directory:
  section: alternatives
  terms: Elastic License 2.0
  steward: Nango
  portability: Which connections require the hosted service?
self_hostable: 'partial'
last_reviewed: null
use_cases:
- id: tools-connections
  research_status: unknown
  braindrive_status: candidate
  reason: Handles refresh and credential storage for connections. It is the self-hostable comparison for the Connections service token backend, against Vercel Connect. Per the 2026-11-08 guide, check edition, licensing, deployment, registered-app coverage and independent owner access before relying on it. Building block 4. [repo](https://github.com/NangoHQ/nango)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#nango
- id: ref-1
  url: https://github.com/NangoHQ/nango
---

# Nango

<!-- view -->
[tools-connections](../categories/tools-connections.md) · [identity-authentication](../categories/identity-authentication.md)

A connection manager for OAuth and API keys. Free self-hosting has fewer features than Nango Cloud.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Nango](../technologies/nango.md) | commercial-service, software | tools-connections | unknown | candidate | Unknown |

**tools-connections** — Handles refresh and credential storage for connections. It is the self-hostable comparison for the Connections service token backend, against Vercel Connect. Per the 2026-11-08 guide, check edition, licensing, deployment, registered-app coverage and independent owner access before relying on it. Building block 4. [repo](https://github.com/NangoHQ/nango)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#nango) · [ref-1](https://github.com/NangoHQ/nango)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Elastic License 2.0, which bars offering a hosted service built on much of its function. Gated on a license review for hosting ([repo](https://github.com/NangoHQ/nango)). Nango Cloud is a paid service.

**Who's behind it.** Nango, a company. It earns money from Nango Cloud and managed self-hosting plans ([repo](https://github.com/NangoHQ/nango)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 3
