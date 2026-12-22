# Identity & Authentication

Who controls identity, credentials and account connections?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [MCP authorization](../technologies/mcp-authorization.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Can the owner reconnect through a new client? |
| [OAuth for native apps (RFC 8252)](../technologies/oauth-for-native-apps-rfc-8252.md) | IETF terms † | IETF | N/A | Does the provider accept a replacement client? |
| [OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)](../technologies/oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693.md) | IETF terms † | IETF | N/A | Does the next issuer preserve the requested scope? |
| [OAuth security best practice (RFC 9700)](../technologies/oauth-security-best-practice-rfc-9700.md) | IETF terms † | IETF | N/A | Which safeguards require provider support? |
| [OIDC (OpenID Connect)](../technologies/oidc-openid-connect.md) | Unknown | OpenID Foundation | N/A | How are accounts matched after an issuer change? |
| [Open Badges 3.0](../technologies/open-badges.md) | 1EdTech specification license | 1EdTech Consortium | N/A | Can a learner export a signed badge and have another app check the achievement and recipient? |
| [Selective Disclosure for JSON Web Tokens (SD-JWT)](../technologies/sd-jwt.md) | IETF Trust provisions | IETF | N/A | Can another verifier check just the result and tell the learner which identifiers remain visible? |
| [SPIFFE, SPIRE and IETF WIMSE](../technologies/spiffe-spire-and-ietf-wimse.md) | Apache-2.0 (SPIFFE and SPIRE), IETF Trust terms (WIMSE draft) | SPIFFE and SPIRE projects (CNCF), IETF WIMSE working group | Yes | Can a new issuer preserve SPIFFE IDs and trust bundles without changes to the apps? |
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](../technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | IETF terms † | IETF | N/A | Can the owner revoke tokens after switching clients? |
| [W3C Verifiable Credentials Data Model 2.0](../technologies/verifiable-credentials.md) | W3C permissive document license | W3C | N/A | Can a second app verify an exported credential after the first wallet closes? |
| [WebAuthn Level 3 (passkeys)](../technologies/webauthn-level-3-passkeys.md) | W3C patent policy, license unchecked † | W3C | N/A | Can the owner sign in after switching devices? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP authorization](../technologies/mcp-authorization.md) | specification | tools-connections | unknown | candidate | Unknown |
| [OAuth for native apps (RFC 8252)](../technologies/oauth-for-native-apps-rfc-8252.md) | standard | identity-authentication | unknown | unknown | Unknown |
| [OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)](../technologies/oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693.md) | standard | identity-authentication | unknown | candidate | Unknown |
| [OAuth security best practice (RFC 9700)](../technologies/oauth-security-best-practice-rfc-9700.md) | standard | identity-authentication | unknown | unknown | Unknown |
| [OIDC (OpenID Connect)](../technologies/oidc-openid-connect.md) | standard | identity-authentication | unknown | candidate | Unknown |
| [Open Badges 3.0](../technologies/open-badges.md) | standard | portable-achievements | prototyped | watching | 2026-12-17 |
| [Selective Disclosure for JSON Web Tokens (SD-JWT)](../technologies/sd-jwt.md) | standard | share-a-result | prototyped | watching | 2026-12-17 |
| [SPIFFE, SPIRE and IETF WIMSE](../technologies/spiffe-spire-and-ietf-wimse.md) | standard, specification, software | agent-identity | researched | watching | 2026-12-22 |
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](../technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | standard | identity-authentication | unknown | candidate | Unknown |
| [W3C Verifiable Credentials Data Model 2.0](../technologies/verifiable-credentials.md) | standard | portable-claims | compared | watching | 2026-12-17 |
| [WebAuthn Level 3 (passkeys)](../technologies/webauthn-level-3-passkeys.md) | standard | identity-authentication | unknown | candidate | Unknown |

</details>

## Emerging open specifications

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | IETF Trust provisions | Individual Internet-Draft authors | Partial | Will another service trust an identity provider the owner runs or chooses? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | specification, protocol | agent-identity | researched | candidate | 2026-12-22 |
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | specification, protocol | permissions-security | researched | watching | 2026-12-22 |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [just-secrets (Vercel Labs)](../technologies/just-secrets-vercel-labs.md) | MIT † | Vercel Labs | Unknown | What must be reconnected on a new device? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [just-secrets (Vercel Labs)](../technologies/just-secrets-vercel-labs.md) | tool | identity-authentication | unknown | candidate | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [1Password](../technologies/1password.md) | Proprietary service, MIT SDKs † | 1Password | Unknown | Can you move secrets and access rules to another vault? |
| [Nango](../technologies/nango.md) | Elastic License 2.0 † | Nango | Partial | Which connections require the hosted service? |
| [Vercel Connect](../technologies/vercel-connect.md) | Proprietary service † | Vercel | Unknown | Which accounts need to be reconnected? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [1Password](../technologies/1password.md) | commercial-service | identity-authentication | unknown | candidate | Unknown |
| [Nango](../technologies/nango.md) | commercial-service, software | tools-connections | unknown | candidate | Unknown |
| [Vercel Connect](../technologies/vercel-connect.md) | commercial-service | tools-connections | unknown | candidate | Unknown |

</details>
<!-- end -->
