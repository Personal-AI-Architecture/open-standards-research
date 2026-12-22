---
id: spiffe-spire-and-ietf-wimse
name: SPIFFE, SPIRE and IETF WIMSE
summary: SPIFFE defines how software identifies itself to other services. SPIRE issues those identities. The IETF WIMSE group is developing related credentials for workloads that cross systems.
categories: [identity-authentication, permissions-security]
types: [standard, specification, software]
licenses:
  - scope: SPIFFE specifications and SPIRE runtime
    identifier: Apache-2.0
    verification: verified
    note: Both project repositories publish the Apache License 2.0.
  - scope: WIMSE Workload Credentials draft
    identifier: IETF Trust Legal Provisions
    verification: verified
    note: The draft cites BCP 78 and BCP 79. Extracted code components must include the Revised BSD license text.
directory:
  section: standards
  terms: Apache-2.0 (SPIFFE and SPIRE), IETF Trust terms (WIMSE draft)
  steward: SPIFFE and SPIRE projects (CNCF), IETF WIMSE working group
  portability: Can a new issuer preserve SPIFFE IDs and trust bundles without changes to the apps?
self_hostable: 'yes'
last_reviewed: '2026-12-22'
use_cases:
  - id: agent-identity
    research_status: researched
    braindrive_status: watching
    reason: An owner can run SPIRE to give each service its own identity. This is useful when several services need to recognize one another across machines. A single laptop may gain little for the work of operating an issuer.
    reconsider_when: Test issuer replacement when agents run across multiple devices, isolated environments or managed infrastructure.
    evidence: [spiffe-site, spiffe-repo, spire-repo, spiffe-overview, spire-concepts, ietf-wimse, workload-creds, wit-svid]
sources:
  - id: spiffe-site
    url: https://spiffe.io/
    accessed: '2026-12-16'
  - id: spiffe-repo
    url: https://github.com/spiffe/spiffe
    accessed: '2026-12-22'
  - id: spire-repo
    url: https://github.com/spiffe/spire
    accessed: '2026-12-22'
  - id: ietf-wimse
    url: https://datatracker.ietf.org/wg/wimse/about/
    accessed: '2026-12-22'
  - id: spiffe-overview
    url: https://spiffe.io/docs/latest/spiffe-about/overview/
    accessed: '2026-12-22'
  - id: spire-concepts
    url: https://spiffe.io/docs/latest/spire-about/spire-concepts/
    accessed: '2026-12-22'
  - id: cncf
    url: https://www.cncf.io/announcements/2022/09/20/spiffe-and-spire-projects-graduate-from-cloud-native-computing-foundation-incubator/
    accessed: '2026-12-22'
  - id: workload-creds
    url: https://datatracker.ietf.org/doc/html/draft-ietf-wimse-workload-creds-03
    accessed: '2026-12-22'
  - id: wit-svid
    url: https://github.com/spiffe/spiffe/blob/main/standards/WIT-SVID.md
    accessed: '2026-12-22'
---

# SPIFFE, SPIRE and IETF WIMSE

<!-- view -->
[identity-authentication](../categories/identity-authentication.md) · [permissions-security](../categories/permissions-security.md)

SPIFFE defines how software identifies itself to other services. SPIRE issues those identities. The IETF WIMSE group is developing related credentials for workloads that cross systems.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [SPIFFE, SPIRE and IETF WIMSE](../technologies/spiffe-spire-and-ietf-wimse.md) | standard, specification, software | agent-identity | researched | watching | 2026-12-22 |

**agent-identity** — An owner can run SPIRE to give each service its own identity. This is useful when several services need to recognize one another across machines. A single laptop may gain little for the work of operating an issuer.

**Reconsideration** — Test issuer replacement when agents run across multiple devices, isolated environments or managed infrastructure.

Sources — [spiffe-site](https://spiffe.io/) · [spiffe-repo](https://github.com/spiffe/spiffe) · [spire-repo](https://github.com/spiffe/spire) · [ietf-wimse](https://datatracker.ietf.org/wg/wimse/about/) · [spiffe-overview](https://spiffe.io/docs/latest/spiffe-about/overview/) · [spire-concepts](https://spiffe.io/docs/latest/spire-about/spire-concepts/) · [cncf](https://www.cncf.io/announcements/2022/09/20/spiffe-and-spire-projects-graduate-from-cloud-native-computing-foundation-incubator/) · [workload-creds](https://datatracker.ietf.org/doc/html/draft-ietf-wimse-workload-creds-03) · [wit-svid](https://github.com/spiffe/spiffe/blob/main/standards/WIT-SVID.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Ownership and tradeoffs

The directory classification follows the [SPIFFE specifications](https://spiffe.io/docs/latest/spiffe-about/overview/). An application can prove its identity with a certificate or a signed token. [SPIRE](https://spiffe.io/docs/latest/spire-about/spire-concepts/) is one implementation an owner can run. It checks the machine and workload before issuing credentials and handles rotation. Both are [graduated CNCF projects](https://www.cncf.io/announcements/2022/09/20/spiffe-and-spire-projects-graduate-from-cloud-native-computing-foundation-incubator/).

An owner moving to another issuer needs to preserve the identities that other services recognize, distribute trusted keys and carry over the rules that decide which workload gets each identity. Implementations differ in the credential formats and trust distribution features they support.

The [WIMSE Workload Credentials draft](https://datatracker.ietf.org/doc/html/draft-ietf-wimse-workload-creds-03) describes a token that binds a workload identity to a public key. SPIFFE's [WIT-SVID profile](https://github.com/spiffe/spiffe/blob/main/standards/WIT-SVID.md) is still incubating. An owner can use SPIRE with X.509 or JWT credentials independently of that work.

## Open questions

- What would an owner have to maintain to let a phone and laptop recognize the same services after replacing one device?
- Which services could accept an identity from an owner's infrastructure when issuing an OAuth token through [WAG](workload-authorization-grant-wag.md)? What additional permission would they require to act for that owner?
