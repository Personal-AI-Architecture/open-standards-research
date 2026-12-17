---
id: machine-payments-protocol-mpp
name: Machine Payments Protocol (MPP)
summary: 'An open protocol that lets software pay for something inside the same web request: the server answers "payment required" with a price, the buyer pays and asks again, and the server returns the result with a receipt. It covers cards, stablecoins and Bitcoin Lightning, can run a tab for many small payments, and has a binding for MCP tool calls. It states it is compatible with x402. The core spec is an internet standards draft. Read from the project''s own pages on 2026-11-11; fees, version
  and date are not stated there.'
categories:
- ai-communication
- payments-commerce
types:
- protocol
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Not confirmed.
directory:
  section: emerging
  terms: Unknown
  steward: Stripe and Tempo (authors)
  portability: Can another payment provider honor the same request?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: ai-communication
  research_status: unknown
  braindrive_status: watching
  reason: A candidate, beside x402 and the agent-checkout protocols, for Your Agent paying an outside service per use, once spending limits and owner approval exist. Also one possible answer to how other creators are paid for apps. Not for Pro packages, where ordinary Stripe checkout is simpler. Building block 14. [overview](https://mpp.dev/overview), [draft spec](https://datatracker.ietf.org/doc/draft-httpauth-payment/)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#machine-payments-protocol-mpp
- id: ref-1
  url: https://mpp.dev/overview
- id: ref-2
  url: https://datatracker.ietf.org/doc/draft-httpauth-payment/
---

# Machine Payments Protocol (MPP)

<!-- view -->
[ai-communication](../categories/ai-communication.md) · [payments-commerce](../categories/payments-commerce.md) · [Compare options](../comparisons/billing.md)

An open protocol that lets software pay for something inside the same web request: the server answers "payment required" with a price, the buyer pays and asks again, and the server returns the result with a receipt. It covers cards, stablecoins and Bitcoin Lightning, can run a tab for many small payments, and has a binding for MCP tool calls. It states it is compatible with x402. The core spec is an internet standards draft. Read from the project's own pages on 2026-11-11; fees, version and date are not stated there.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Machine Payments Protocol (MPP)](../technologies/machine-payments-protocol-mpp.md) | protocol | ai-communication | unknown | watching | Unknown |

**ai-communication** — A candidate, beside x402 and the agent-checkout protocols, for Your Agent paying an outside service per use, once spending limits and owner approval exist. Also one possible answer to how other creators are paid for apps. Not for Pro packages, where ordinary Stripe checkout is simpler. Building block 14. [overview](https://mpp.dev/overview), [draft spec](https://datatracker.ietf.org/doc/draft-httpauth-payment/)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#machine-payments-protocol-mpp) · [ref-1](https://mpp.dev/overview) · [ref-2](https://datatracker.ietf.org/doc/draft-httpauth-payment/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Not confirmed.

**Who's behind it.** Stripe and Tempo wrote it together; the software kits are maintained by Tempo Labs and Wevm ([overview](https://mpp.dev/overview)).

**Original classification** — 3. If needed · Consider · BrainDrive phases 3, 5
