# How can we bill for usage and keep the customer relationship?

[Payments catalog](../categories/payments-commerce.md) · [Evidence policy](../methodology.md)

BrainDrive wants to sell directly and reserve credit **before** a paid run starts. Treat these as independent requirements. A payment processor can collect money while a separate meter tracks consumption. Neither function alone proves that two simultaneous requests cannot spend the same balance.

## Evidence matrix

These are working conclusions from the linked historical evaluations. Commercial terms and current feature availability need fresh verification.

| Option | Role | Implication for this decision |
|---|---|---|
| [Stripe](../technologies/stripe.md) | Processing and subscriptions | Reported in use for payments. Invoice-time credits alone leave a gap before a run. |
| [Metronome](../technologies/metronome.md) | Usage pricing and drawdown | Check reservation semantics and availability before relying on real-time totals. |
| [OpenMeter](../technologies/openmeter.md) | Meter and credits | Candidate alongside Stripe. Test concurrent holds and refunds. |
| [Lago](../technologies/lago.md) and [Flexprice](../technologies/flexprice.md) | Wallets and billing | Check which functions can run independently and which require a paid edition. |
| [Kill Bill](../technologies/kill-bill.md) | Subscription platform | Investigate if operating a billing stack is worthwhile. Prepaid holds remain unproven. |
| [Autumn](../technologies/autumn.md) | Entitlements over Stripe | Could govern access to plans. Resolve licensing before adoption. |
| [UniBee](../technologies/unibee.md) | Gateway-independent billing | Refresh the maintenance assessment before investing in integration. |
| [Polar](../technologies/polar.md), [Paddle and Lemon Squeezy](../technologies/paddle-and-lemon-squeezy.md) | Merchant of record | A third party sells to the customer. Revisit if outsourcing sales and tax is the goal. |

## Ownership assessment

- **Concern — ownership and economic independence.** Merchant-of-record options change who sells. Builders wanting less tax administration may prefer this arrangement.
- **Limited — replaceability, interoperability and effort.** Separate the processor from the credit ledger. A replacement still needs customer mapping and balance reconciliation.
- **Unknown — portability, deployment, licensing, governance and maturity.** Verify export and restore, current license scope, pricing control and operational evidence for the selected combination.

## Next experiment

Keep existing payment processing during the trial. Compare OpenMeter and Metronome with the same synthetic balance of 10 credits. Start two simultaneous requests for 7 each. Require exactly one reservation, release on cancellation, one settlement despite a retry, and a portable transaction history whose replay yields the same balance. Record failures and operating costs. No result is claimed here.
