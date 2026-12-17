# Can I prove a skill without disclosing my full record?

A learner changes apps and applies for a job. The employer needs to know whether the applicant passed a spreadsheet assessment. The learner wants to keep the score, email and unrelated coursework private.

**Start with a small, separately signed badge.** Ask the issuer for one achievement with clear criteria and only the recipient information needed to match it to the applicant. Where both sides support selective disclosure, the learner can also share a pass claim from a richer record. If the issuer signed only a numeric score, neither deleting the score nor having an AI infer a pass creates a signed pass claim.

## What travels

| Layer | What it contributes | What still needs agreement |
|---|---|---|
| [W3C Verifiable Credentials 2.0](../technologies/verifiable-credentials.md) | A model for who claims what about whom. | How the claim is signed, exchanged and checked. The employer decides which issuers it trusts. |
| [Open Badges 3.0](../technologies/open-badges.md) | One achievement, its criteria, issuer and recipient. Evidence can be linked. | Which proof format the wallet accepts and how the employer identifies the applicant. |
| [SD-JWT](../technologies/sd-jwt.md) | An issuer can make particular claims optional to reveal. | Which claims are mandatory, which profile both sides use and whether the presenter must prove control of a key. |

In the [local trial](../experiments/portable-credentials.md), an exported badge passed a second program's checks. The edited badge failed signature verification. A **separate** SD-JWT disclosed a pass without the score or email. Both the subject identifier and the repeated issuer signature allowed correlation. A valid presentation could omit the pass field unless the employer explicitly required it.

## Choosing a disclosure method

- **A small badge** works when the issuer can issue a record safe to share in full. Inspect every field, including evidence links. The [1EdTech host certification guide](https://standards.1edtech.org/open-badges/specifications/standards/v3p0/cert) gives a useful procurement test for import and export without metadata loss.
- **SD-JWT** is useful when the issuer offers a choice of claims and the receiver supports the same format. [RFC 9901](https://www.rfc-editor.org/rfc/rfc9901.html) describes linkability and optional key binding. Require fresh challenges and the correct audience when proof of possession matters. The [W3C profile](https://www.w3.org/TR/vc-jose-cose/) and [IETF credential draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-sd-jwt-vc-28) use different media types. Generic support for JWTs is insufficient.
- **Other options for linked data** include the [W3C ECDSA Recommendation](https://www.w3.org/TR/vc-di-ecdsa/) with `ecdsa-sd-2023`, which lets a holder derive a proof while retaining mandatory statements. The [December 2026 BBS Candidate Recommendation Draft](https://www.w3.org/TR/2026/CRD-vc-di-bbs-20261216/) targets unlinkable derived proofs. Repeating a stable identifier can still identify the learner. Neither suite was tested here.

## Ownership rubric

Ratings apply to the learner's task. The comparison covers a complete minimal badge and a separate SD-JWT with an issuer-provided pass field. The common data model alone cannot complete the task. The source links below support the ratings alongside the [experiment](../experiments/portable-credentials.md).

| Dimension | Minimal badge | Selectively disclosed result |
|---|---|---|
| Ownership | **Limited.** The learner can keep the file. [Linked evidence](https://www.imsglobal.org/spec/ob/v3p0/) can disappear. | **Limited.** The learner needs the original disclosures and any bound key. The issuer decides which fields can be hidden. |
| Portability | **Limited.** A second program read the award. Wallet export and import remain untested. | **Limited.** A second program checked one claim. Restoring a wallet with its keys remains untested. |
| Replaceability | **Limited.** A different verifier still needs trusted issuer keys and any applicable [status data](https://www.w3.org/TR/vc-bitstring-status-list/). | **Limited.** A new verifier needs the same profile and issuer trust. A non-exportable holder key may require reissuance. |
| Deployment freedom | **Meets** for the tested local file and signature checks with an existing public key. | **Meets** for the tested local selection and verification using [published software](https://github.com/openwallet-foundation-labs/identity-common-ts). |
| Interoperability | **Limited.** [W3C test results](https://w3c.github.io/vc-data-model-2.0-test-suite/) vary by implementation. Check badge proof support separately. | **Limited.** The two credential profiles above differ. The trial used the base RFC only. |
| Licensing | **Limited.** The [1EdTech grant](https://www.1edtech.org/standards/specification-license) permits royalty-free implementation with conditions including attribution and restricts document derivatives. | **Meets** for implementing the public RFC. [Extracted code](https://www.rfc-editor.org/rfc/rfc9901.html) carries separate notice requirements. |
| Governance | **Limited.** 1EdTech maintains the specification and certification program. The school controls awards. | **Limited.** The IETF defines disclosure. Issuers and verifiers choose their policies. |
| Economic independence | **Unknown.** The trial used no paid host. Real issuance and reissue costs are unknown. | **Unknown.** Local selection needed no service. Wallet recovery and verifier fees remain unknown. |
| Maturity | **Meets** for a published final standard with a certification process. | **Limited.** RFC 9901 is published. The reviewed IETF credential profile is still a draft. |
| Implementation effort | **Limited.** File import is only the first step. Recipient checks, issuer trust and status handling remain. | **Concern.** Add disclosure storage, consent previews, profile negotiation and key recovery to those checks. |

## Implications for BrainDrive and other builders

Keep the original in private storage. Use a replaceable reader to extract search terms and display the issuer, achievement, criteria, recipient and last check time. Before any assistant sends proof, show the recipient and exact outgoing fields, including stable identifiers and links. Require approval for that specific share. Avoid copying the full credential into chat history, logs or a public profile.

Report signature validity, issuer trust, recipient match, expiration and revocation separately. If a required status service is unavailable, show the outstanding check. A signature alone cannot establish the quality of the assessment.

BrainDrive prefers permissive software licenses. Check wallet, verifier and service terms independently. These are research options. No product adoption or architectural requirement follows from this comparison.

## Next test

Use a consenting test issuer and two independent wallets. Export from the first, disable access to it, import into the second and present to an independent verifier. Compare the signed original, criteria, identifiers and actual data sent. Repeat with a different applicant, an expired award, a revoked award, a missing status service and a replayed challenge. Require the verifier to explain each failure. Reconsider broader adoption only after the learner can recover and share the record without rejoining the original service.
