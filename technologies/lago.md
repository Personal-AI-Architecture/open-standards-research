---
id: lago
name: Lago
summary: Open usage-based billing with metering, subscriptions, invoices, wallets and prepaid credits. Active, about weekly releases.
categories:
- payments-commerce
types:
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: AGPL-3.0 for the platform; SDKs and MCP server are MIT. Fine if only BrainDrive hosts it, a poor fit to ship inside owner installs.
directory:
  section: implementations
  terms: AGPL-3.0 platform, MIT SDKs
  steward: Lago
  portability: Can another system reproduce invoices from usage data?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: payments-commerce
  research_status: compared
  braindrive_status: candidate
  reason: The fuller open option, but its real-time wallet balance, the piece our spec needs, is a paid Premium feature. Building block 14. [repo](https://github.com/getlago/lago).
  reconsider_when: null
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#lago
- id: ref-1
  url: https://github.com/getlago/lago
- id: ref-2
  url: https://getlago.com/pricing
- id: comparison
  url: ../comparisons/billing.md
---

# Lago

<!-- view -->
[payments-commerce](../categories/payments-commerce.md) · [Compare options](../comparisons/billing.md)

Open usage-based billing with metering, subscriptions, invoices, wallets and prepaid credits. Active, about weekly releases.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Lago](../technologies/lago.md) | software | payments-commerce | compared | candidate | Unknown |

**payments-commerce** — The fuller open option, but its real-time wallet balance, the piece our spec needs, is a paid Premium feature. Building block 14. [repo](https://github.com/getlago/lago).

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#lago) · [ref-1](https://github.com/getlago/lago) · [ref-2](https://getlago.com/pricing) · [comparison](../comparisons/billing.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** AGPL-3.0 for the platform; SDKs and MCP server are MIT. Fine if only BrainDrive hosts it, a poor fit to ship inside owner installs.

**Who's behind it.** Lago, which also sells a hosted Cloud and Premium features ([pricing](https://getlago.com/pricing)). Funding not confirmed.

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 5
