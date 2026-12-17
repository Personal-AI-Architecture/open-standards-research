---
id: openmeter
name: OpenMeter
summary: 'Open metering and billing for AI and API products: usage events, per-customer totals, credit balances and invoices. Beta.'
categories:
- payments-commerce
types:
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Apache 2.0.
directory:
  section: implementations
  terms: Apache-2.0
  steward: Unknown
  portability: Can you export raw events and rebuild meter totals?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: payments-commerce
  research_status: compared
  braindrive_status: candidate
  reason: An open metering and credit layer on top of Stripe, if a spike shows it meets the reservation rules. Building block 14. [repo](https://github.com/openmeterio/openmeter).
  reconsider_when: null
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#openmeter
- id: ref-1
  url: https://github.com/openmeterio/openmeter
- id: ref-2
  url: https://openmeter.io
- id: comparison
  url: ../comparisons/billing.md
---

# OpenMeter

<!-- view -->
[payments-commerce](../categories/payments-commerce.md) · [Compare options](../comparisons/billing.md)

Open metering and billing for AI and API products: usage events, per-customer totals, credit balances and invoices. Beta.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [OpenMeter](../technologies/openmeter.md) | software | payments-commerce | compared | candidate | Unknown |

**payments-commerce** — An open metering and credit layer on top of Stripe, if a spike shows it meets the reservation rules. Building block 14. [repo](https://github.com/openmeterio/openmeter).

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#openmeter) · [ref-1](https://github.com/openmeterio/openmeter) · [ref-2](https://openmeter.io) · [comparison](../comparisons/billing.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Apache 2.0.

**Who's behind it.** Branded "OpenMeter by Kong"; the terms of Kong's involvement are not confirmed ([openmeter.io](https://openmeter.io)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 5
