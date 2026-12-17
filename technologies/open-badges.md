---
id: open-badges
name: Open Badges 3.0
summary: A standard for a signed record of one achievement, including who earned it, who awarded it and what the learner had to do.
types: [standard]
categories: [identity-authentication]
licenses:
  - scope: Open Badges specification and implementation grant
    identifier: 1EdTech Specification Document License
    verification: verified
    note: 1EdTech grants royalty-free implementation rights under conditions including attribution. Its license restricts changes to the specification. Certification is separate.
directory:
  section: standards
  terms: 1EdTech specification license
  steward: 1EdTech Consortium
  portability: Can a learner export a signed badge and have another app check the achievement and recipient?
self_hostable: not-applicable
last_reviewed: '2026-12-17'
use_cases:
  - id: portable-achievements
    research_status: prototyped
    braindrive_status: watching
    reason: A synthetic badge carried the skill and criteria without a score. A second program verified the signature. Removing an optional field from the signed payload broke verification even though it still passed the schema check.
    reconsider_when: Try a real issuer and two independent wallets, then verify recipient identity and revocation after export.
    report: trial
    outcome: Local signature and schema checks passed. Wallet exchange and certification remain untested.
    evidence: [specification, schema, certification, comparison, trial]
sources:
  - id: specification
    url: https://www.imsglobal.org/spec/ob/v3p0/
    accessed: '2026-12-17'
  - id: schema
    url: https://purl.imsglobal.org/spec/ob/v3p0/schema/json/ob_v3p0_achievementcredential_schema.json
    accessed: '2026-12-17'
  - id: certification
    url: https://standards.1edtech.org/open-badges/specifications/standards/v3p0/cert
    accessed: '2026-12-17'
  - id: license
    url: https://www.1edtech.org/standards/specification-license
    accessed: '2026-12-17'
  - id: comparison
    url: ../comparisons/portable-credentials.md
  - id: trial
    url: ../experiments/portable-credentials.md
---

# Open Badges 3.0

<!-- view -->
[identity-authentication](../categories/identity-authentication.md)

A standard for a signed record of one achievement, including who earned it, who awarded it and what the learner had to do.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Open Badges 3.0](../technologies/open-badges.md) | standard | portable-achievements | prototyped | watching | 2026-12-17 |

**portable-achievements** — A synthetic badge carried the skill and criteria without a score. A second program verified the signature. Removing an optional field from the signed payload broke verification even though it still passed the schema check.

**Reconsideration** — Try a real issuer and two independent wallets, then verify recipient identity and revocation after export.

Sources — [specification](https://www.imsglobal.org/spec/ob/v3p0/) · [schema](https://purl.imsglobal.org/spec/ob/v3p0/schema/json/ob_v3p0_achievementcredential_schema.json) · [certification](https://standards.1edtech.org/open-badges/specifications/standards/v3p0/cert) · [license](https://www.1edtech.org/standards/specification-license) · [comparison](../comparisons/portable-credentials.md) · [trial](../experiments/portable-credentials.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Ownership and tradeoffs

The 1EdTech final release reviewed here (document 1.4.5) uses the [W3C credential model](verifiable-credentials.md). A badge can point to evidence. Exporting it does not guarantee future access to a portfolio, evidence file or issuer website.

Request a separate badge with only the information needed for the decision. Preview the recipient identifier, criteria and evidence links before sharing. A verifier needs an independent way to match the recipient to the applicant. A badge image alone may omit the signed record.
