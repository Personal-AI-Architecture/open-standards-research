---
id: just-secrets-vercel-labs
name: just-secrets (Vercel Labs)
summary: Native OS secret storage for Node on macOS, Windows and Linux (per Codex review 2026-11-07).
categories:
- identity-authentication
- permissions-security
types:
- tool
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: MIT ([repo](https://github.com/vercel-labs/just-secrets), per Codex review 2026-11-07).
directory:
  section: implementations
  terms: MIT
  steward: Vercel Labs
  portability: What must be reconnected on a new device?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: identity-authentication
  research_status: unknown
  braindrive_status: candidate
  reason: Keychain storage inside the desktop broker; agents never receive raw values. Building block 4. [repo](https://github.com/vercel-labs/just-secrets)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#just-secrets-vercel-labs
- id: ref-1
  url: https://github.com/vercel-labs/just-secrets
---

# just-secrets (Vercel Labs)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

Native OS secret storage for Node on macOS, Windows and Linux (per Codex review 2026-11-07).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [just-secrets (Vercel Labs)](../technologies/just-secrets-vercel-labs.md) | tool | identity-authentication | unknown | candidate | Unknown |

**identity-authentication** — Keychain storage inside the desktop broker; agents never receive raw values. Building block 4. [repo](https://github.com/vercel-labs/just-secrets)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#just-secrets-vercel-labs) · [ref-1](https://github.com/vercel-labs/just-secrets)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** MIT ([repo](https://github.com/vercel-labs/just-secrets), per Codex review 2026-11-07).

**Who's behind it.** Vercel Labs ([repo](https://github.com/vercel-labs/just-secrets)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 3
