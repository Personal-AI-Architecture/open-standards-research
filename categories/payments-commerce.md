# Payments & Commerce

How do builders bill and transact directly with customers?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

[Compare options](../comparisons/billing.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Emerging open specifications

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Machine Payments Protocol (MPP)](../technologies/machine-payments-protocol-mpp.md) | Unknown | Stripe and Tempo (authors) | N/A | Can another payment provider honor the same request? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Machine Payments Protocol (MPP)](../technologies/machine-payments-protocol-mpp.md) | protocol | ai-communication | unknown | watching | Unknown |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Flexprice](../technologies/flexprice.md) | AGPL-3.0 core, enterprise separate † | Squirrelly Technologies | Unknown | Which billing functions require enterprise code? |
| [Kill Bill](../technologies/kill-bill.md) | Apache-2.0 † | The Billing Project | Unknown | Can you migrate subscriptions to another processor? |
| [Lago](../technologies/lago.md) | AGPL-3.0 platform, MIT SDKs † | Lago | Unknown | Can another system reproduce invoices from usage data? |
| [OpenMeter](../technologies/openmeter.md) | Apache-2.0 † | Unknown | Unknown | Can you export raw events and rebuild meter totals? |
| [UniBee](../technologies/unibee.md) | AGPL-3.0 † | UniBee team | Unknown | Can customers switch payment gateways? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Flexprice](../technologies/flexprice.md) | software | payments-commerce | compared | watching | Unknown |
| [Kill Bill](../technologies/kill-bill.md) | software | payments-commerce | compared | watching | Unknown |
| [Lago](../technologies/lago.md) | software | payments-commerce | compared | candidate | Unknown |
| [OpenMeter](../technologies/openmeter.md) | software | payments-commerce | compared | candidate | Unknown |
| [UniBee](../technologies/unibee.md) | software | payments-commerce | compared | set-aside | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Metronome (Stripe usage-based billing)](../technologies/metronome.md) | Proprietary service † | Stripe | Unknown | Can you move price schedules and prepaid balances? |
| [Paddle and Lemon Squeezy](../technologies/paddle-and-lemon-squeezy.md) | Proprietary services † | Paddle and Lemon Squeezy | Unknown | Who controls customer relationships after a move? |
| [Polar](../technologies/polar.md) | Apache-2.0 repo, service separate † | Polar | Unknown | Can the seller migrate existing subscriptions? |
| [Stripe (payments, Billing, Meters and credit grants)](../technologies/stripe.md) | Proprietary service, MIT SDKs † | Stripe | Unknown | What must customers reauthorize when moving? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Metronome (Stripe usage-based billing)](../technologies/metronome.md) | commercial-service | payments-commerce | compared | candidate | Unknown |
| [Paddle and Lemon Squeezy](../technologies/paddle-and-lemon-squeezy.md) | commercial-service | direct-selling | compared | set-aside | Unknown |
| [Polar](../technologies/polar.md) | commercial-service, software | direct-selling | compared | set-aside | Unknown |
| [Stripe (payments, Billing, Meters and credit grants)](../technologies/stripe.md) | commercial-service | payments | compared | in-use | Unknown |
| [Stripe (payments, Billing, Meters and credit grants)](../technologies/stripe.md) | commercial-service | billing | compared | candidate | Unknown |

</details>

## Pending classification

Mixed or incomplete evidence. These entries stay outside the open directory until reviewed.

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Autumn](../technologies/autumn.md) | Server license unknown † | Unknown | Unknown | Can you move entitlements away from Stripe? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Autumn](../technologies/autumn.md) | software | payments-commerce | compared | set-aside | Unknown |

</details>
<!-- end -->
