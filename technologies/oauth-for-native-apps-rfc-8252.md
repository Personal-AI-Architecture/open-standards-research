---
id: oauth-for-native-apps-rfc-8252
name: OAuth for native apps (RFC 8252)
summary: 'The IETF best-practice guide (BCP 212) for OAuth 2.0 in native apps: use the system browser, not an embedded view, and redirect back to the app.'
categories:
- identity-authentication
types:
- standard
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: An IETF RFC. Copyright is held by the IETF Trust and the authors under the IETF legal provisions (RFC 9700 uses the same terms; this page not rechecked for 8252).
directory:
  section: standards
  terms: IETF terms
  steward: IETF
  portability: Does the provider accept a replacement client?
self_hostable: 'not-applicable'
last_reviewed: null
use_cases:
- id: identity-authentication
  research_status: unknown
  braindrive_status: unknown
  reason: Guidance the broker follows for desktop installs. A desktop install cannot protect a shared confidential secret, so none ships in it. The guide treats this and RFC 9700 as required guidance. Provider requirements are still checked case by case. Building blocks 4, 12. [RFC page](https://www.rfc-editor.org/info/rfc8252)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#oauth-for-native-apps-rfc-8252
- id: ref-1
  url: https://www.rfc-editor.org/info/rfc8252
---

# OAuth for native apps (RFC 8252)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md)

The IETF best-practice guide (BCP 212) for OAuth 2.0 in native apps: use the system browser, not an embedded view, and redirect back to the app.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [OAuth for native apps (RFC 8252)](../technologies/oauth-for-native-apps-rfc-8252.md) | standard | identity-authentication | unknown | unknown | Unknown |

**identity-authentication** — Guidance the broker follows for desktop installs. A desktop install cannot protect a shared confidential secret, so none ships in it. The guide treats this and RFC 9700 as required guidance. Provider requirements are still checked case by case. Building blocks 4, 12. [RFC page](https://www.rfc-editor.org/info/rfc8252)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#oauth-for-native-apps-rfc-8252) · [ref-1](https://www.rfc-editor.org/info/rfc8252)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** An IETF RFC. Copyright is held by the IETF Trust and the authors under the IETF legal provisions (RFC 9700 uses the same terms; this page not rechecked for 8252).

**Who's behind it.** The Internet Engineering Task Force (IETF) ([RFC page](https://www.rfc-editor.org/info/rfc8252)).

**Original classification** — 1. Starting with · Use as is · BrainDrive phases 3
