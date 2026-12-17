---
id: verifiable-credentials
name: W3C Verifiable Credentials Data Model 2.0
summary: A common way to describe claims that an issuer makes about someone or something, so another application can check who signed them and whether they changed.
types: [standard]
categories: [identity-authentication]
licenses:
  - scope: W3C Recommendation
    identifier: W3C permissive document license
    verification: verified
    note: The W3C permissive document license covers the specification. Wallets and verification libraries have their own terms.
directory:
  section: standards
  terms: W3C permissive document license
  steward: W3C
  portability: Can a second app verify an exported credential after the first wallet closes?
self_hostable: not-applicable
last_reviewed: '2026-12-17'
use_cases:
  - id: portable-claims
    research_status: compared
    braindrive_status: watching
    reason: An owner could keep the original credential and use another verifier. The receiver still needs compatible proof support, a trusted issuer key and a way to check status when applicable.
    reconsider_when: Test an export between independent wallets after removing access to the original wallet, including an unavailable status service.
    evidence: [model, interoperability, status, badges, comparison]
sources:
  - id: model
    url: https://www.w3.org/TR/vc-data-model-2.0/
    accessed: '2026-12-17'
  - id: interoperability
    url: https://w3c.github.io/vc-data-model-2.0-test-suite/
    accessed: '2026-12-17'
  - id: status
    url: https://www.w3.org/TR/vc-bitstring-status-list/
    accessed: '2026-12-17'
  - id: badges
    url: https://www.imsglobal.org/spec/ob/v3p0/
    accessed: '2026-12-17'
  - id: comparison
    url: ../comparisons/portable-credentials.md
---

# W3C Verifiable Credentials Data Model 2.0

<!-- view -->
[identity-authentication](../categories/identity-authentication.md)

A common way to describe claims that an issuer makes about someone or something, so another application can check who signed them and whether they changed.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [W3C Verifiable Credentials Data Model 2.0](../technologies/verifiable-credentials.md) | standard | portable-claims | compared | watching | 2026-12-17 |

**portable-claims** — An owner could keep the original credential and use another verifier. The receiver still needs compatible proof support, a trusted issuer key and a way to check status when applicable.

**Reconsideration** — Test an export between independent wallets after removing access to the original wallet, including an unavailable status service.

Sources — [model](https://www.w3.org/TR/vc-data-model-2.0/) · [interoperability](https://w3c.github.io/vc-data-model-2.0-test-suite/) · [status](https://www.w3.org/TR/vc-bitstring-status-list/) · [badges](https://www.imsglobal.org/spec/ob/v3p0/) · [comparison](../comparisons/portable-credentials.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Ownership and tradeoffs

The holder can differ from the person a claim describes. An assistant holding a file on someone's behalf needs explicit permission to present it. A verifier still decides whether to trust the issuer for that particular claim.

Keep the signed original apart from searchable summaries. A copied file may outlive its wallet while the issuer's keys, linked evidence and status information disappear. Record when checks last succeeded and surface any checks that can no longer be made.

The [badge experiment](../experiments/portable-credentials.md) exercised a specific achievement format. Broader wallet exchange remains untested.
