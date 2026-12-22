# Can a learner share a pass without sharing a score?

**2026-12-17 · Local prototype · Synthetic data only**

Yes, when the issuer cooperates. We checked two separate paths. One issuer signed a small badge that never included a score. Another example used the same test key to sign a result with optional fields. The learner could withhold the score in the second case. Both examples exposed the learner identifier.

## What we tested

A Node process issued a spreadsheet skills badge using the compact JWS option in [Open Badges 3.0 §8.2](https://www.imsglobal.org/spec/ob/v3p0/#jwt-proof). A separate Python process read the exported file, used a local public key, checked the signature and compared the claims against the [1EdTech schema](https://purl.imsglobal.org/spec/ob/v3p0/schema/json/ob_v3p0_achievementcredential_schema.json). The issuer, learner and achievement use synthetic identifiers.

For a separate [RFC 9901](https://www.rfc-editor.org/rfc/rfc9901.html) token, the issuer marked pass, score and email as disclosable. The learner and verifier used separate instances of the [OpenWallet Foundation Labs library](https://github.com/openwallet-foundation-labs/identity-common-ts). Python independently checked the signed envelope and digest of the one transmitted disclosure. This second payload has no badge semantics.

| Check | Observed result |
|---|---|
| Export and verify | Python accepted the badge signature and schema, matched issuer, subject, award ID and start time, and read the skill. |
| Edit the signed badge | Removing the optional issuer name and re-encoding left the schema valid. Signature verification failed. |
| Inspect the learner's original | The full SD-JWT revealed the score of 92 and a synthetic email. Sending the original would have disclosed both. |
| Inspect the employer's copy | Both processes found the issuer, subject, skill and pass result. Python checked that the only disclosure was `passed=true` and that its digest was signed. |
| Change the disclosed result | The SD-JWT verifier rejected a modified disclosure. |
| Withhold the result | Generic verification succeeded without a pass field. Requiring the field caused rejection. A relying application must also check its value. |
| Require holder proof | Requiring a key-binding challenge rejected the unbound presentation. A signed pass alone cannot identify the presenter. |
| Compare two presentations | The issuer JWT was identical with and without the pass field. Either it or the exposed subject can link the two. |

## Reproduce

Run from the repository root with Node.js 22 and Python 3.12. The original run used Node.js 22.23.3 and Python 3.12.13. Setup needs network access. The two scripts run offline after setup and write only synthetic fixtures in the scratch directory. The schema checksum pins the reviewed bytes. A changed schema needs review before repeating the comparison.

```sh
scratch=$(mktemp -d)
cp experiments/portable-credentials/issue.mjs experiments/portable-credentials/check.py "$scratch/"
cd "$scratch" || exit 1
npm init -y
npm install --ignore-scripts --no-audit --no-fund --save-exact @sd-jwt/core@0.25.1 jose@6.3.1
python3.12 -m venv venv
venv/bin/python -m pip install 'jsonschema[format]==4.25.1' 'PyJWT[crypto]==2.10.1' cryptography==51.0.1
curl -fsSL https://purl.imsglobal.org/spec/ob/v3p0/schema/json/ob_v3p0_achievementcredential_schema.json -o schema.json
node issue.mjs && venv/bin/python check.py
```

See [issuance and disclosure checks](portable-credentials/issue.mjs) and [independent fixture checks](portable-credentials/check.py). Each run creates a new key pair in memory and writes the public key separately. Successful runs print three messages and exit zero. These optional dependencies are separate from the library build.

## Limits

The test harness supplied the key. It cannot establish the school's authority or that the learner earned anything. No live issuer, wallet, employer, recipient identity check, JSON-LD expansion, key rotation, revocation service or positive holder-binding flow was tested. The Python disclosure check covers one flat fixture only. Neither script should process real credentials.

The results support a [comparison of sharing options](../comparisons/portable-credentials.md). They establish neither 1EdTech certification nor interoperability between commercial wallets.
