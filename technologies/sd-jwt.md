---
id: sd-jwt
name: Selective Disclosure for JSON Web Tokens (SD-JWT)
summary: A way to share selected claims from a signed token, such as a passing result while keeping the exact score private.
types: [standard]
categories: [identity-authentication, permissions-security]
licenses:
  - scope: RFC 9901 text and extracted code components
    identifier: IETF Trust Legal Provisions
    verification: verified
    note: RFC 9901 cites BCP 78 and the IETF Trust terms. Extracted code components require the Revised BSD license text. Library licenses are separate.
directory:
  section: standards
  terms: IETF Trust provisions
  steward: IETF
  portability: Can another verifier check just the result and tell the learner which identifiers remain visible?
self_hostable: not-applicable
last_reviewed: '2026-12-17'
use_cases:
  - id: share-a-result
    research_status: prototyped
    braindrive_status: watching
    reason: A learner shared a signed pass result while withholding a score and email. The issuer chose which fields could be withheld. The stable subject and repeated signed token still allowed correlation.
    reconsider_when: Test two independent wallets and a verifier that requires holder proof, checks the intended recipient and rejects reused challenges.
    report: trial
    outcome: Local disclosure and tamper checks passed. The example lacked holder binding and remained linkable.
    evidence: [rfc, implementation, comparison, trial]
sources:
  - id: rfc
    url: https://www.rfc-editor.org/rfc/rfc9901.html
    accessed: '2026-12-17'
  - id: implementation
    url: https://github.com/openwallet-foundation-labs/identity-common-ts
    accessed: '2026-12-17'
  - id: w3c-profile
    url: https://www.w3.org/TR/vc-jose-cose/
    accessed: '2026-12-17'
  - id: ietf-draft
    url: https://datatracker.ietf.org/doc/html/draft-ietf-oauth-sd-jwt-vc-28
    accessed: '2026-12-17'
  - id: comparison
    url: ../comparisons/portable-credentials.md
  - id: trial
    url: ../experiments/portable-credentials.md
---

# Selective Disclosure for JSON Web Tokens (SD-JWT)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

A way to share selected claims from a signed token, such as a passing result while keeping the exact score private.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Selective Disclosure for JSON Web Tokens (SD-JWT)](../technologies/sd-jwt.md) | standard | share-a-result | prototyped | watching | 2026-12-17 |

**share-a-result** — A learner shared a signed pass result while withholding a score and email. The issuer chose which fields could be withheld. The stable subject and repeated signed token still allowed correlation.

**Reconsideration** — Test two independent wallets and a verifier that requires holder proof, checks the intended recipient and rejects reused challenges.

Sources — [rfc](https://www.rfc-editor.org/rfc/rfc9901.html) · [implementation](https://github.com/openwallet-foundation-labs/identity-common-ts) · [w3c-profile](https://www.w3.org/TR/vc-jose-cose/) · [ietf-draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-sd-jwt-vc-28) · [comparison](../comparisons/portable-credentials.md) · [trial](../experiments/portable-credentials.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Ownership and tradeoffs

Keep the token and its disclosures private. A wallet needs the original disclosures to reveal optional fields later. Anyone receiving that full bundle may read them. A score alone does not let the wallet manufacture a signed pass result.

The base RFC defines how to disclose claims. The W3C credential profile uses `application/vc+sd-jwt`. The separate IETF SD-JWT VC draft reviewed here uses `application/dc+sd-jwt`. Check the exact profile and recipient support before choosing an implementation. Neither format can be assumed to work with an [Open Badges](open-badges.md) verifier.
