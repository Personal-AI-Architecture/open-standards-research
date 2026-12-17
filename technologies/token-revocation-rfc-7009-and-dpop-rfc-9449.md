---
id: token-revocation-rfc-7009-and-dpop-rfc-9449
name: Token revocation (RFC 7009) and DPoP (RFC 9449)
summary: Two IETF standards for access tokens. RFC 7009 lets a client revoke a token. RFC 9449 (DPoP) ties a token to the client's key, with replay checks. The MCP spec does not require either, and DPoP is not in the listed MCP extensions.
categories:
- identity-authentication
- permissions-security
types:
- standard
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Open IETF standards, free to implement; software licenses depend on the library used.
directory:
  section: standards
  terms: IETF terms
  steward: IETF
  portability: Can the owner revoke tokens after switching clients?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: identity-authentication
  research_status: unknown
  braindrive_status: candidate
  reason: Revocation could back the Gateway's access grants, if the sign-in server offers the endpoint. DPoP is optional hardening. No host support for DPoP was found. Building block 12. [RFC 7009](https://datatracker.ietf.org/doc/html/rfc7009), [RFC 9449](https://datatracker.ietf.org/doc/html/rfc9449)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#token-revocation-rfc-7009-and-dpop-rfc-9449
- id: ref-1
  url: https://datatracker.ietf.org/doc/html/rfc7009
- id: ref-2
  url: https://datatracker.ietf.org/doc/html/rfc9449
---

# Token revocation (RFC 7009) and DPoP (RFC 9449)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

Two IETF standards for access tokens. RFC 7009 lets a client revoke a token. RFC 9449 (DPoP) ties a token to the client's key, with replay checks. The MCP spec does not require either, and DPoP is not in the listed MCP extensions.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](../technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | standard | identity-authentication | unknown | candidate | Unknown |

**identity-authentication** — Revocation could back the Gateway's access grants, if the sign-in server offers the endpoint. DPoP is optional hardening. No host support for DPoP was found. Building block 12. [RFC 7009](https://datatracker.ietf.org/doc/html/rfc7009), [RFC 9449](https://datatracker.ietf.org/doc/html/rfc9449)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#token-revocation-rfc-7009-and-dpop-rfc-9449) · [ref-1](https://datatracker.ietf.org/doc/html/rfc7009) · [ref-2](https://datatracker.ietf.org/doc/html/rfc9449)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Open IETF standards, free to implement; software licenses depend on the library used.

**Who's behind it.** The IETF. Both are Proposed Standards.

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
