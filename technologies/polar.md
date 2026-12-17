---
id: polar
name: Polar
summary: 'A billing platform and merchant of record for AI products: it sells on your behalf and bills tokens, runs and credits.'
categories:
- payments-commerce
types:
- commercial-service
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache 2.0 repo; self-hosting not confirmed.
directory:
  section: alternatives
  terms: Apache-2.0 repo, service separate
  steward: Polar
  portability: Can the seller migrate existing subscriptions?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: direct-selling
  research_status: compared
  braindrive_status: set-aside
  reason: BrainDrive wants to remain the seller.
  reconsider_when: Revisit if outsourcing merchant-of-record duties becomes desirable.
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#polar
- id: ref-1
  url: https://polar.sh/docs/documentation/polar-as-merchant-of-record/fees
- id: comparison
  url: ../comparisons/billing.md
---

# Polar

<!-- view -->
[payments-commerce](../categories/payments-commerce.md) · [Compare options](../comparisons/billing.md)

A billing platform and merchant of record for AI products: it sells on your behalf and bills tokens, runs and credits.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Polar](../technologies/polar.md) | commercial-service, software | direct-selling | compared | set-aside | Unknown |

**direct-selling** — BrainDrive wants to remain the seller.

**Reconsideration** — Revisit if outsourcing merchant-of-record duties becomes desirable.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#polar) · [ref-1](https://polar.sh/docs/documentation/polar-as-merchant-of-record/fees) · [comparison](../comparisons/billing.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**Where it could help us.** Parked: as merchant of record it would be the seller, which conflicts with BrainDrive selling directly.

**License.** Apache 2.0 repo; self-hosting not confirmed.

**Who's behind it.** Polar, which earns per-transaction fees ([fees](https://polar.sh/docs/documentation/polar-as-merchant-of-record/fees)).

**Original classification** — 4. Parked · Set aside · BrainDrive phases 5
