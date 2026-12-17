---
id: oauth-security-best-practice-rfc-9700
name: OAuth security best practice (RFC 9700)
summary: The IETF best-practice guide for OAuth 2.0 security, published as BCP 240.
categories:
- identity-authentication
- permissions-security
types:
- standard
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: An IETF RFC. Copyright is held by the IETF Trust and the authors under the IETF legal provisions, and code parts must carry the Revised BSD License text ([RFC page](https://www.rfc-editor.org/info/rfc9700)).
directory:
  section: standards
  terms: IETF terms
  steward: IETF
  portability: Which safeguards require provider support?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: identity-authentication
  research_status: unknown
  braindrive_status: unknown
  reason: 'Guidance the broker follows: safe flows for connections, with no confidential shared secret in desktop installs. Tokens are tied to the client and machine, so they do not move with an agent. Building blocks 4, 12.'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#oauth-security-best-practice-rfc-9700
- id: ref-1
  url: https://www.rfc-editor.org/info/rfc9700
---

# OAuth security best practice (RFC 9700)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

The IETF best-practice guide for OAuth 2.0 security, published as BCP 240.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [OAuth security best practice (RFC 9700)](../technologies/oauth-security-best-practice-rfc-9700.md) | standard | identity-authentication | unknown | unknown | Unknown |

**identity-authentication** — Guidance the broker follows: safe flows for connections, with no confidential shared secret in desktop installs. Tokens are tied to the client and machine, so they do not move with an agent. Building blocks 4, 12.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#oauth-security-best-practice-rfc-9700) · [ref-1](https://www.rfc-editor.org/info/rfc9700)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** An IETF RFC. Copyright is held by the IETF Trust and the authors under the IETF legal provisions, and code parts must carry the Revised BSD License text ([RFC page](https://www.rfc-editor.org/info/rfc9700)).

**Who's behind it.** The Internet Engineering Task Force (IETF) ([RFC page](https://www.rfc-editor.org/info/rfc9700)).

**Original classification** — 1. Starting with · Use as is · BrainDrive phases 3
