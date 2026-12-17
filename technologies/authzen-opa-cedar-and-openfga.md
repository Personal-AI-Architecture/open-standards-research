---
id: authzen-opa-cedar-and-openfga
name: AuthZEN, OPA, Cedar and OpenFGA
summary: AuthZEN 1.0 is a Final OpenID spec (January 2026) for asking "is this allowed". OPA, Cedar and OpenFGA are engines that answer. They are alternatives, not a set of three.
categories:
- permissions-security
types:
- protocol
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: 'AuthZEN: spec license not confirmed. OPA, Cedar and OpenFGA: Apache 2.0 ([OPA](https://github.com/open-policy-agent/opa), [Cedar](https://github.com/cedar-policy/cedar), [OpenFGA](https://github.com/openfga/openfga)).'
directory:
  section: standards
  terms: AuthZEN terms unknown, engines Apache-2.0
  steward: OpenID Foundation (AuthZEN)
  portability: Can policy decisions survive an engine swap?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: permissions-security
  research_status: unknown
  braindrive_status: candidate
  reason: Decision machinery for permissions. Building block 6.
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#authzen-opa-cedar-and-openfga
- id: ref-1
  url: https://github.com/open-policy-agent/opa
- id: ref-2
  url: https://github.com/cedar-policy/cedar
- id: ref-3
  url: https://github.com/openfga/openfga
- id: ref-4
  url: https://openid.net/specs/authorization-api-1_0.html
- id: ref-5
  url: https://github.com/cedar-policy/cedar/blob/main/self-assessment.md
---

# AuthZEN, OPA, Cedar and OpenFGA

<!-- view -->
[permissions-security](../categories/permissions-security.md)

AuthZEN 1.0 is a Final OpenID spec (January 2026) for asking "is this allowed". OPA, Cedar and OpenFGA are engines that answer. They are alternatives, not a set of three.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [AuthZEN, OPA, Cedar and OpenFGA](../technologies/authzen-opa-cedar-and-openfga.md) | protocol, software | permissions-security | unknown | candidate | Unknown |

**permissions-security** — Decision machinery for permissions. Building block 6.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#authzen-opa-cedar-and-openfga) · [ref-1](https://github.com/open-policy-agent/opa) · [ref-2](https://github.com/cedar-policy/cedar) · [ref-3](https://github.com/openfga/openfga) · [ref-4](https://openid.net/specs/authorization-api-1_0.html) · [ref-5](https://github.com/cedar-policy/cedar/blob/main/self-assessment.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** AuthZEN: spec license not confirmed. OPA, Cedar and OpenFGA: Apache 2.0 ([OPA](https://github.com/open-policy-agent/opa), [Cedar](https://github.com/cedar-policy/cedar), [OpenFGA](https://github.com/openfga/openfga)).

**Who's behind it.** AuthZEN: the OpenID Foundation's AuthZEN working group, with editors from Aserto, Axiomatics and SGNL ([spec](https://openid.net/specs/authorization-api-1_0.html)). OPA: a CNCF graduated project ([repo](https://github.com/open-policy-agent/opa)). Cedar: a CNCF Sandbox project, built at AWS and used in AWS products ([repo](https://github.com/cedar-policy/cedar/blob/main/self-assessment.md)). OpenFGA: a CNCF incubating project, used in production by Auth0 FGA ([repo](https://github.com/openfga/openfga)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 3
