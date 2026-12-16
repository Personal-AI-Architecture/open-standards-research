---
id: workload-authorization-grant-wag
name: Workload Authorization Grant (WAG)
summary: An IETF Internet-Draft (draft-carleton-workload-authz-grant) profiling RFC 7523 JWT Authorization Grant so autonomous AI agents and workloads obtain scoped OAuth access tokens with per-agent identity, audit trails, and revocation instead of shared API keys or human logins.
categories:
- identity-authentication
- permissions-security
types:
- specification
- protocol
licenses:
- scope: specification
  identifier: null
  verification: verified
  note: IETF Trust Legal Provisions and BCP 78/79; extracted code Revised BSD (Internet-Draft work in progress).
self_hostable: partial
last_reviewed: '2026-12-16'
use_cases:
- id: agent-identity
  research_status: researched
  braindrive_status: candidate
  reason: Gives each autonomous agent a non-reassignable cryptographic identity (sub) and short-lived signed JWT assertions (urn:ietf:params:oauth:token-type:wag) exchanged for scoped OAuth tokens, closing the shared-key and human-impersonation attribution gap across MCP servers and external APIs. Designed primarily for platform-hosted issuers; for user-owned PAA systems, the owner's Auth component would need to serve as the trusted issuer.
  reconsider_when: Revisit as the IETF draft stabilizes toward RFC status and client/MCP server support matures beyond early beta.
  evidence:
  - ietf-wag
  - ietf-rfc7523
- id: permissions-security
  research_status: researched
  braindrive_status: watching
  reason: Enables per-agent least-privilege scoping and single-agent revocation without rotating shared credentials. Pairs with RFC 9396 Rich Authorization Requests and RFC 8693 Token Exchange inside the broker.
  reconsider_when: Promote to candidate for BrainDrive Phase 3/4 once external service providers accept owner-hosted WAG issuers.
  evidence:
  - ietf-wag
sources:
- id: ietf-wag
  url: https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/
  accessed: '2026-12-16'
- id: ietf-rfc7523
  url: https://datatracker.ietf.org/doc/html/rfc7523
  accessed: '2026-12-16'
- id: ietf-trust
  url: https://trustee.ietf.org/license-info
  accessed: '2026-12-16'
---

# Workload Authorization Grant (WAG)

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

An IETF Internet-Draft (draft-carleton-workload-authz-grant) profiling RFC 7523 JWT Authorization Grant so autonomous AI agents and workloads obtain scoped OAuth access tokens with per-agent identity, audit trails, and revocation instead of shared API keys or human logins.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | specification, protocol | agent-identity | researched | candidate | 2026-12-16 |
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | specification, protocol | permissions-security | researched | watching | 2026-12-16 |

**agent-identity** — Gives each autonomous agent a non-reassignable cryptographic identity (sub) and short-lived signed JWT assertions (urn:ietf:params:oauth:token-type:wag) exchanged for scoped OAuth tokens, closing the shared-key and human-impersonation attribution gap across MCP servers and external APIs. Designed primarily for platform-hosted issuers; for user-owned PAA systems, the owner's Auth component would need to serve as the trusted issuer.

**Reconsideration** — Revisit as the IETF draft stabilizes toward RFC status and client/MCP server support matures beyond early beta.

**permissions-security** — Enables per-agent least-privilege scoping and single-agent revocation without rotating shared credentials. Pairs with RFC 9396 Rich Authorization Requests and RFC 8693 Token Exchange inside the broker.

**Reconsideration** — Promote to candidate for BrainDrive Phase 3/4 once external service providers accept owner-hosted WAG issuers.

Sources — [ietf-wag](https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/) · [ietf-rfc7523](https://datatracker.ietf.org/doc/html/rfc7523) · [ietf-trust](https://trustee.ietf.org/license-info)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Ownership and tradeoffs

- Co-authored by engineers from Anthropic, OpenAI, Okta, Ping Identity, and Defakto Security, and rolling out in early beta for hosted agent environments (such as Claude Tag and Claude Managed Agents) and MCP servers.
- Eliminates static shared API keys and human-credential impersonation by giving each workload a permanent, non-reassignable `sub` claim and exchanging short-lived signed JWTs (`urn:ietf:params:oauth:token-type:wag`) for narrowly scoped OAuth access tokens.
- Tradeoff for Personal AI Architecture (PAA) and user-owned systems: WAG relies on a pre-configured trust relationship between an authorization server and an agent platform's issuer keys. That fits enterprise IdPs and cloud platforms well, but in a self-hosted personal AI system the owner's own Auth component must act as the issuer and external services must accept owner-hosted trust metadata.

## Open questions

- How can owner-hosted personal AI Auth components establish lightweight trust with external OAuth authorization servers and MCP servers without relying on a centralized enterprise identity provider?
- How will WAG compose in practice with MCP authorization, RFC 9396 Rich Authorization Requests, and RFC 8693 Token Exchange inside local credential brokers?
