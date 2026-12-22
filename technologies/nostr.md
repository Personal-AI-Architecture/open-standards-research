---
id: nostr
name: Nostr
summary: An open protocol where an owner's identity is a cryptographic key pair and messages are signed. Its optional specs (NIPs) include signed HTTP authentication (NIP-98) and signer interfaces (NIP-07, NIP-46).
categories:
- ai-communication
types:
- protocol
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: The NIPs are public domain ([NIPs README](https://github.com/nostr-protocol/nips), read 2026-11-09). Licenses of client and relay software vary and were not rechecked.
directory:
  section: standards
  terms: Public domain (NIPs)
  steward: Community
  portability: Can the owner move keys and switch relays?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: ai-communication
  research_status: unknown
  braindrive_status: watching
  reason: An optional owner-identity candidate behind PAA Auth. It is not mandatory. It does not replace OAuth, delegated grants or account recovery, and key rotation and lost-device recovery need their own design. Specialists never get the owner's private key. Building block 12. [NIP-98](https://github.com/nostr-protocol/nips/blob/master/98.md)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#nostr
- id: ref-1
  url: https://github.com/nostr-protocol/nips/blob/master/98.md
- id: ref-2
  url: https://github.com/nostr-protocol/nips
---

# Nostr

<!-- view -->
[ai-communication](../categories/ai-communication.md)

An open protocol where an owner's identity is a cryptographic key pair and messages are signed. Its optional specs (NIPs) include signed HTTP authentication (NIP-98) and signer interfaces (NIP-07, NIP-46).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Nostr](../technologies/nostr.md) | protocol | ai-communication | unknown | watching | Unknown |

**ai-communication** — An optional owner-identity candidate behind PAA Auth. It is not mandatory. It does not replace OAuth, delegated grants or account recovery, and key rotation and lost-device recovery need their own design. Specialists never get the owner's private key. Building block 12. [NIP-98](https://github.com/nostr-protocol/nips/blob/master/98.md)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#nostr) · [ref-1](https://github.com/nostr-protocol/nips/blob/master/98.md) · [ref-2](https://github.com/nostr-protocol/nips)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** The NIPs are public domain ([NIPs README](https://github.com/nostr-protocol/nips), read 2026-11-09). Licenses of client and relay software vary and were not rechecked.

**Who's behind it.** No single company. An open community that keeps the NIPs repository on GitHub ([repo](https://github.com/nostr-protocol/nips)).

**Original classification** — 3. If needed · Consider · BrainDrive phases 3
