---
id: 1password
name: 1Password
summary: A commercial password and secrets manager with developer tools, including SDKs and a CLI for reading secrets in code.
categories:
- identity-authentication
- permissions-security
types:
- commercial-service
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Proprietary service. Its JavaScript and Go SDKs are MIT ([JavaScript SDK](https://github.com/1Password/onepassword-sdk-js), [Go SDK](https://github.com/1Password/onepassword-sdk-go), read 2026-11-09). Other products not rechecked.
directory:
  section: alternatives
  terms: Proprietary service, MIT SDKs
  steward: 1Password
  portability: Can you move secrets and access rules to another vault?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: identity-authentication
  research_status: unknown
  braindrive_status: candidate
  reason: A candidate for credential storage and controlled use by the local broker, so the model and untrusted code never see raw values. It has not been verified as an end-to-end OAuth broker for any provider's consent, refresh and revocation. Building block 4. [developer docs](https://developer.1password.com/docs/sdks/)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#1password
- id: ref-1
  url: https://developer.1password.com/docs/sdks/
- id: ref-2
  url: https://github.com/1Password/onepassword-sdk-js
- id: ref-3
  url: https://github.com/1Password/onepassword-sdk-go
---

# 1Password

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

A commercial password and secrets manager with developer tools, including SDKs and a CLI for reading secrets in code.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [1Password](../technologies/1password.md) | commercial-service | identity-authentication | unknown | candidate | Unknown |

**identity-authentication** — A candidate for credential storage and controlled use by the local broker, so the model and untrusted code never see raw values. It has not been verified as an end-to-end OAuth broker for any provider's consent, refresh and revocation. Building block 4. [developer docs](https://developer.1password.com/docs/sdks/)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#1password) · [ref-1](https://developer.1password.com/docs/sdks/) · [ref-2](https://github.com/1Password/onepassword-sdk-js) · [ref-3](https://github.com/1Password/onepassword-sdk-go)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Proprietary service. Its JavaScript and Go SDKs are MIT ([JavaScript SDK](https://github.com/1Password/onepassword-sdk-js), [Go SDK](https://github.com/1Password/onepassword-sdk-go), read 2026-11-09). Other products not rechecked.

**Who's behind it.** 1Password, a private company that earns from subscriptions (not rechecked).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 3
