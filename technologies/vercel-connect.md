---
id: vercel-connect
name: Vercel Connect
summary: A Vercel runtime credential broker, GA 2026-08-25, with 100+ preset connectors and a directory of 1,000+ managed, preset and experimental providers ([GA details](https://vercel.com/changelog/vercel-connect-ga), per Codex review 2026-11-07). The token backend is Vercel's. It is not sold as a white-label service. With Vercel-managed apps, the consent screen shows Vercel's client. With our own client ID the consent screen shows our brand, but the callback is connect.vercel.com. The managed list
  is Slack, GitHub, Linear, Microsoft, Snowflake and Salesforce, with no Google. Callers must be Vercel-linked projects, so a desktop app would need a Vercel team token and Connect is usable only behind our own hosted service. Vercel's service terms bar routing non-public personal (financial) information, health information and cardholder data through it without Vercel's written approval. Token export is not stated. Pro costs $3 per 1,000 token requests ([docs](https://vercel.com/docs/connect), [pricing](https://vercel.com/docs/connect/pricing),
  [connectors](https://vercel.com/docs/connect/concepts/connectors), [tokens](https://vercel.com/docs/connect/concepts/tokens), [providers](https://vercel.com/docs/connect/providers), [service terms](https://vercel.com/legal/service-terms#connect), checked 2026-11-09).
categories:
- tools-connections
- identity-authentication
types:
- commercial-service
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Proprietary service. The SDK is Apache 2.0 per the Library notes (not rechecked).
directory:
  section: alternatives
  terms: Proprietary service
  steward: Vercel
  portability: Which accounts need to be reconnected?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: tools-connections
  research_status: unknown
  braindrive_status: candidate
  reason: 'A candidate token backend behind the BrainDrive Connections service, with our own registrations. It is not the service itself and not a way to skip our registrations. A model for how the host holds credentials so sandboxes never keep them. Before relying on it: confirm customer-facing use and financial data with Vercel, and compare with Nango, which can be self-hosted. Building blocks 4, 12.'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-connect
- id: ref-1
  url: https://vercel.com/changelog/vercel-connect-ga
- id: ref-2
  url: https://vercel.com/docs/connect
- id: ref-3
  url: https://vercel.com/docs/connect/pricing
- id: ref-4
  url: https://vercel.com/docs/connect/concepts/connectors
- id: ref-5
  url: https://vercel.com/docs/connect/concepts/tokens
- id: ref-6
  url: https://vercel.com/docs/connect/providers
- id: ref-7
  url: https://vercel.com/legal/service-terms#connect
---

# Vercel Connect

<!-- view -->
[tools-connections](../categories/tools-connections.md) · [identity-authentication](../categories/identity-authentication.md)

A Vercel runtime credential broker, GA 2026-08-25, with 100+ preset connectors and a directory of 1,000+ managed, preset and experimental providers ([GA details](https://vercel.com/changelog/vercel-connect-ga), per Codex review 2026-11-07). The token backend is Vercel's. It is not sold as a white-label service. With Vercel-managed apps, the consent screen shows Vercel's client. With our own client ID the consent screen shows our brand, but the callback is connect.vercel.com. The managed list is Slack, GitHub, Linear, Microsoft, Snowflake and Salesforce, with no Google. Callers must be Vercel-linked projects, so a desktop app would need a Vercel team token and Connect is usable only behind our own hosted service. Vercel's service terms bar routing non-public personal (financial) information, health information and cardholder data through it without Vercel's written approval. Token export is not stated. Pro costs $3 per 1,000 token requests ([docs](https://vercel.com/docs/connect), [pricing](https://vercel.com/docs/connect/pricing), [connectors](https://vercel.com/docs/connect/concepts/connectors), [tokens](https://vercel.com/docs/connect/concepts/tokens), [providers](https://vercel.com/docs/connect/providers), [service terms](https://vercel.com/legal/service-terms#connect), checked 2026-11-09).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Vercel Connect](../technologies/vercel-connect.md) | commercial-service | tools-connections | unknown | candidate | Unknown |

**tools-connections** — A candidate token backend behind the BrainDrive Connections service, with our own registrations. It is not the service itself and not a way to skip our registrations. A model for how the host holds credentials so sandboxes never keep them. Before relying on it: confirm customer-facing use and financial data with Vercel, and compare with Nango, which can be self-hosted. Building blocks 4, 12.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-connect) · [ref-1](https://vercel.com/changelog/vercel-connect-ga) · [ref-2](https://vercel.com/docs/connect) · [ref-3](https://vercel.com/docs/connect/pricing) · [ref-4](https://vercel.com/docs/connect/concepts/connectors) · [ref-5](https://vercel.com/docs/connect/concepts/tokens) · [ref-6](https://vercel.com/docs/connect/providers) · [ref-7](https://vercel.com/legal/service-terms#connect)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Proprietary service. The SDK is Apache 2.0 per the Library notes (not rechecked).

**Who's behind it.** Vercel.

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 3
