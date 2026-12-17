---
id: oidc-openid-connect
name: OIDC (OpenID Connect)
summary: The standard for signing users in. It proves who a user is, not what an agent may do. Core 1.0 is Final (errata set 2, December 2023).
categories:
- identity-authentication
types:
- standard
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Not confirmed. The pages read did not show a license or IPR notice ([spec](https://openid.net/specs/openid-connect-core-1_0.html)).
directory:
  section: standards
  terms: Unknown
  steward: OpenID Foundation
  portability: How are accounts matched after an issuer change?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: identity-authentication
  research_status: unknown
  braindrive_status: candidate
  reason: User sign-in for a hosted service. Building block 12.
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#oidc-openid-connect
- id: ref-1
  url: https://openid.net/specs/openid-connect-core-1_0.html
- id: ref-2
  url: https://openid.net/developers/how-connect-works/
---

# OIDC (OpenID Connect)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md)

The standard for signing users in. It proves who a user is, not what an agent may do. Core 1.0 is Final (errata set 2, December 2023).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [OIDC (OpenID Connect)](../technologies/oidc-openid-connect.md) | standard | identity-authentication | unknown | candidate | Unknown |

**identity-authentication** — User sign-in for a hosted service. Building block 12.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#oidc-openid-connect) · [ref-1](https://openid.net/specs/openid-connect-core-1_0.html) · [ref-2](https://openid.net/developers/how-connect-works/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Not confirmed. The pages read did not show a license or IPR notice ([spec](https://openid.net/specs/openid-connect-core-1_0.html)).

**Who's behind it.** The OpenID Foundation ([site](https://openid.net/developers/how-connect-works/)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 4
