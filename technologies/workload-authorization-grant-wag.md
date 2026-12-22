---
id: workload-authorization-grant-wag
name: Workload Authorization Grant (WAG)
summary: A draft way for an agent to request an OAuth access token under its own identity without registering every agent as a separate client.
categories: [identity-authentication, permissions-security]
types: [specification, protocol]
licenses:
  - scope: Internet-Draft and extracted code components
    identifier: IETF Trust Legal Provisions
    verification: verified
    note: The draft cites BCP 78 and BCP 79. Extracted code components must include the Revised BSD license text.
directory:
  section: emerging
  terms: IETF Trust provisions
  steward: Individual Internet-Draft authors
  portability: Will another service trust an identity provider the owner runs or chooses?
self_hostable: partial
last_reviewed: '2026-12-22'
use_cases:
  - id: agent-identity
    research_status: researched
    braindrive_status: candidate
    reason: A service can recognize a new agent from a provider it already trusts. An owner who moves an agent to another platform may have to establish trust again.
    reconsider_when: Test an owner-operated issuer with two independent authorization servers, then move the agent and check which access rules survive.
    evidence: [ietf-wag, ietf-rfc7523, speakeasy, batchu, anthropic]
  - id: permissions-security
    research_status: researched
    braindrive_status: watching
    reason: The authorization server decides what the identified agent may do. Acting on a person's behalf needs a separate delegation mechanism.
    reconsider_when: Check whether an owner can limit one agent to a single resource, withdraw access and account for tokens already issued.
    evidence: [ietf-wag, speakeasy]
sources:
  - id: ietf-wag
    url: https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant-02
    accessed: '2026-12-22'
  - id: ietf-rfc7523
    url: https://datatracker.ietf.org/doc/html/rfc7523
    accessed: '2026-12-16'
  - id: ietf-trust
    url: https://trustee.ietf.org/license-info
    accessed: '2026-12-16'
  - id: speakeasy
    url: https://www.speakeasy.com/blog/workload-authorization-grant-in-practice
    accessed: '2026-12-22'
  - id: batchu
    url: https://x.com/sagar_batchu/status/2135050206609641678
    accessed: '2026-12-22'
  - id: anthropic
    url: https://claude.com/resources/articles/workload-authorization-grant
    accessed: '2026-12-22'
---

# Workload Authorization Grant (WAG)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

A draft way for an agent to request an OAuth access token under its own identity without registering every agent as a separate client.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | specification, protocol | agent-identity | researched | candidate | 2026-12-22 |
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | specification, protocol | permissions-security | researched | watching | 2026-12-22 |

**agent-identity** — A service can recognize a new agent from a provider it already trusts. An owner who moves an agent to another platform may have to establish trust again.

**Reconsideration** — Test an owner-operated issuer with two independent authorization servers, then move the agent and check which access rules survive.

**permissions-security** — The authorization server decides what the identified agent may do. Acting on a person's behalf needs a separate delegation mechanism.

**Reconsideration** — Check whether an owner can limit one agent to a single resource, withdraw access and account for tokens already issued.

Sources — [ietf-wag](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant-02) · [ietf-rfc7523](https://datatracker.ietf.org/doc/html/rfc7523) · [ietf-trust](https://trustee.ietf.org/license-info) · [speakeasy](https://www.speakeasy.com/blog/workload-authorization-grant-in-practice) · [batchu](https://x.com/sagar_batchu/status/2135050206609641678) · [anthropic](https://claude.com/resources/articles/workload-authorization-grant)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Ownership and tradeoffs

Imagine creating a new agent for each project. If every service required an administrator to register every agent, the paperwork would grow with every project. [Sagar Batchu estimates](https://x.com/sagar_batchu/status/2135050206609641678) that organizations create agents at 100 times the rate they create cloud Lambda functions. His post gives no measurement method. The scaling problem applies even at much smaller volumes.

[WAG](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant-02#section-5) builds on cloud workload identity. An authorization server trusts a workload identity provider once. The provider signs a short-lived assertion naming the agent, which the agent exchanges for an access token. The server can apply its own rules to an agent it has never seen. The draft forbids requiring separate OAuth client registration for each agent.

[Anthropic reports beta support](https://claude.com/resources/articles/workload-authorization-grant) in Claude Tag and Claude Managed Agents. Batchu says Speakeasy converted its internal implementation to WAG. [Speakeasy describes](https://www.speakeasy.com/blog/workload-authorization-grant-in-practice) how administrators can add a custom OpenID Connect issuer and set access rules. These are vendor reports. We have yet to test an owner-operated issuer with either service.

## Open questions

Could a BrainDrive owner run their own identity provider or choose one independently of the platform running their agents? The draft leaves each service to decide how it establishes trust. A custom issuer setting gives us a way to test that question.

If the agent needs to act for its owner, how will the service verify the owner's permission and honor its withdrawal? WAG covers a workload acting on its own behalf. A separate step would have to establish delegation.
