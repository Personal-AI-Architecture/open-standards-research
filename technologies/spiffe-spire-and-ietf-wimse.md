---
id: spiffe-spire-and-ietf-wimse
name: SPIFFE, SPIRE and IETF WIMSE
summary: CNCF graduated cryptographic workload identity standard (SPIFFE) and runtime (SPIRE), alongside the IETF WIMSE working group standardizing multi-system workload identity tokens (WIT) without static secrets or cloud-vendor lock-in.
categories:
- identity-authentication
- permissions-security
types:
- standard
- specification
- software
licenses:
- scope: SPIFFE specifications and SPIRE runtime
  identifier: Apache-2.0
  verification: verified
  note: CNCF graduated projects under Apache License 2.0.
- scope: IETF WIMSE drafts
  identifier: null
  verification: verified
  note: IETF Trust Legal Provisions and BCP 78/79; extracted code Revised BSD.
self_hostable: 'yes'
last_reviewed: '2026-12-16'
use_cases:
- id: agent-identity
  research_status: researched
  braindrive_status: watching
  reason: Vendor-neutral, fully self-hostable cryptographic workload identity (X.509 and JWT SVIDs) and multi-system workload tokens (WIMSE). Strong fit for self-hosted PAA clusters and multi-agent runtimes, though heavier than a single-laptop Phase 1 personal AI needs today.
  reconsider_when: Revisit for Phase 3/4 autonomous agents, multi-device personal clusters, or BrainDrive Managed Hosting.
  evidence:
  - spiffe-site
  - spiffe-repo
  - spire-repo
  - ietf-wimse
sources:
- id: spiffe-site
  url: https://spiffe.io/
  accessed: '2026-12-16'
- id: spiffe-repo
  url: https://github.com/spiffe/spiffe
  accessed: '2026-12-16'
- id: spire-repo
  url: https://github.com/spiffe/spire
  accessed: '2026-12-16'
- id: ietf-wimse
  url: https://datatracker.ietf.org/wg/wimse/about/
  accessed: '2026-12-16'
---

# SPIFFE, SPIRE and IETF WIMSE

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

CNCF graduated cryptographic workload identity standard (SPIFFE) and runtime (SPIRE), alongside the IETF WIMSE working group standardizing multi-system workload identity tokens (WIT) without static secrets or cloud-vendor lock-in.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [SPIFFE, SPIRE and IETF WIMSE](../technologies/spiffe-spire-and-ietf-wimse.md) | standard, specification, software | agent-identity | researched | watching | 2026-12-16 |

**agent-identity** — Vendor-neutral, fully self-hostable cryptographic workload identity (X.509 and JWT SVIDs) and multi-system workload tokens (WIMSE). Strong fit for self-hosted PAA clusters and multi-agent runtimes, though heavier than a single-laptop Phase 1 personal AI needs today.

**Reconsideration** — Revisit for Phase 3/4 autonomous agents, multi-device personal clusters, or BrainDrive Managed Hosting.

Sources — [spiffe-site](https://spiffe.io/) · [spiffe-repo](https://github.com/spiffe/spiffe) · [spire-repo](https://github.com/spiffe/spire) · [ietf-wimse](https://datatracker.ietf.org/wg/wimse/about/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Ownership and tradeoffs

- Governed neutrally through the Cloud Native Computing Foundation (CNCF graduated status, Apache 2.0) and the IETF WIMSE working group, avoiding proprietary cloud-provider lock-in.
- Fully self-hostable cryptographic workload identities (X.509 and JWT SVIDs issued and rotated automatically via SPIRE) paired with emerging IETF WIMSE Workload Identity Tokens (WIT) for multi-system chains.
- Tradeoff for personal AI systems: operating SPIRE adds infrastructure and key-attestation complexity that is unnecessary for a single-user laptop install in Phase 1, making it better suited to multi-service deployments, autonomous agent sandboxes, and hosted infrastructure.

## Open questions

- What minimal, zero-ops subset of SPIFFE/WIMSE primitives fits a single-owner self-hosted PAA installation across a laptop and phone?
- How will IETF WIMSE Workload Identity Tokens converge with OAuth Workload Authorization Grant (WAG) for cross-organization MCP and API delegation?
