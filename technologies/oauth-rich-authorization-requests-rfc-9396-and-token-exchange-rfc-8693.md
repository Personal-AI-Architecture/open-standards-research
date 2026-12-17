---
id: oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693
name: OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)
summary: Two IETF standards. RFC 9396 adds structured `authorization_details` for fine-grained actions, resources and amounts. RFC 8693 lets a holder exchange a credential for a narrower, short-lived delegated token (per Codex review 2026-11-07).
categories:
- identity-authentication
- permissions-security
types:
- standard
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: IETF Trust and BCP 78; extracted code Revised BSD ([RFC 9396](https://datatracker.ietf.org/doc/html/rfc9396), [RFC 8693](https://datatracker.ietf.org/doc/rfc8693/), per Codex review 2026-11-07).
directory:
  section: standards
  terms: IETF terms
  steward: IETF
  portability: Does the next issuer preserve the requested scope?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: identity-authentication
  research_status: unknown
  braindrive_status: candidate
  reason: RFC 9396 maps to approval cards and broker policy; RFC 8693 fits only when the broker does the exchange and the service call, so tokens never reach agents. Building blocks 4, 6. [RFC 9396](https://datatracker.ietf.org/doc/html/rfc9396), [RFC 8693](https://datatracker.ietf.org/doc/rfc8693/)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693
- id: ref-1
  url: https://datatracker.ietf.org/doc/html/rfc9396
- id: ref-2
  url: https://datatracker.ietf.org/doc/rfc8693/
---

# OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

Two IETF standards. RFC 9396 adds structured `authorization_details` for fine-grained actions, resources and amounts. RFC 8693 lets a holder exchange a credential for a narrower, short-lived delegated token (per Codex review 2026-11-07).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)](../technologies/oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693.md) | standard | identity-authentication | unknown | candidate | Unknown |

**identity-authentication** — RFC 9396 maps to approval cards and broker policy; RFC 8693 fits only when the broker does the exchange and the service call, so tokens never reach agents. Building blocks 4, 6. [RFC 9396](https://datatracker.ietf.org/doc/html/rfc9396), [RFC 8693](https://datatracker.ietf.org/doc/rfc8693/)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693) · [ref-1](https://datatracker.ietf.org/doc/html/rfc9396) · [ref-2](https://datatracker.ietf.org/doc/rfc8693/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** IETF Trust and BCP 78; extracted code Revised BSD ([RFC 9396](https://datatracker.ietf.org/doc/html/rfc9396), [RFC 8693](https://datatracker.ietf.org/doc/rfc8693/), per Codex review 2026-11-07).

**Who's behind it.** The IETF ([RFC 9396](https://datatracker.ietf.org/doc/html/rfc9396), [RFC 8693](https://datatracker.ietf.org/doc/rfc8693/)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 3
