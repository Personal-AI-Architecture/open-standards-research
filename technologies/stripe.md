---
id: stripe
name: Stripe (payments, Billing, Meters and credit grants)
summary: Payments, subscriptions, tax, invoices, refunds and a customer portal, with Meters for usage and credit grants for prepaid credits. BrainDrive already takes payments through Stripe.
categories:
- payments-commerce
types:
- commercial-service
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Proprietary hosted service; its SDKs are MIT ([stripe-node](https://github.com/stripe/stripe-node)).
directory:
  section: alternatives
  terms: Proprietary service, MIT SDKs
  steward: Stripe
  portability: What must customers reauthorize when moving?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: payments
  research_status: compared
  braindrive_status: in-use
  reason: The source reports BrainDrive taking payments through Stripe.
  reconsider_when: null
  evidence:
  - legacy
  - comparison
- id: billing
  research_status: compared
  braindrive_status: candidate
  reason: Covers money movement and managed hosting subscriptions. Its basic credit grants reconcile only at invoice time and let a customer go past their balance, so they do not meet the Billing spec's reserve-before-run rule on their own. Building block 14.
  reconsider_when: Verify reservation before execution.
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#stripe-payments-billing-meters-and-credit-grants
- id: ref-1
  url: https://github.com/stripe/stripe-node
- id: ref-2
  url: https://stripe.com/billing/pricing
- id: comparison
  url: ../comparisons/billing.md
---

# Stripe (payments, Billing, Meters and credit grants)

<!-- view -->
[payments-commerce](../categories/payments-commerce.md) · [Compare options](../comparisons/billing.md)

Payments, subscriptions, tax, invoices, refunds and a customer portal, with Meters for usage and credit grants for prepaid credits. BrainDrive already takes payments through Stripe.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Stripe (payments, Billing, Meters and credit grants)](../technologies/stripe.md) | commercial-service | payments | compared | in-use | Unknown |
| [Stripe (payments, Billing, Meters and credit grants)](../technologies/stripe.md) | commercial-service | billing | compared | candidate | Unknown |

**payments** — The source reports BrainDrive taking payments through Stripe.

**billing** — Covers money movement and managed hosting subscriptions. Its basic credit grants reconcile only at invoice time and let a customer go past their balance, so they do not meet the Billing spec's reserve-before-run rule on their own. Building block 14.

**Reconsideration** — Verify reservation before execution.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#stripe-payments-billing-meters-and-credit-grants) · [ref-1](https://github.com/stripe/stripe-node) · [ref-2](https://stripe.com/billing/pricing) · [comparison](../comparisons/billing.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**Where it could help us.** Covers money movement and managed hosting subscriptions. Its basic credit grants reconcile only at invoice time and let a customer go past their balance, so they do not meet the Billing spec's reserve-before-run rule on their own. Building block 14.

**License.** Proprietary hosted service; its SDKs are MIT ([stripe-node](https://github.com/stripe/stripe-node)).

**Who's behind it.** Stripe. Billing costs 0.7% of billing volume on pay-as-you-go, plus card fees ([pricing](https://stripe.com/billing/pricing)). Stripe announced it is acquiring OpenRouter, which BrainDrive Models uses (OpenRouter post, 2026-08-19; closing not confirmed).

**Original classification** — 1. Starting with · Use as is (payments); Consider (billing) · BrainDrive phases 2, 3, 5
