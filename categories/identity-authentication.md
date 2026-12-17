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
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](../technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | IETF terms † | IETF | N/A | Can the owner revoke tokens after switching clients? |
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
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](../technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | standard | identity-authentication | unknown | candidate | Unknown |
| [WebAuthn Level 3 (passkeys)](../technologies/webauthn-level-3-passkeys.md) | standard | identity-authentication | unknown | candidate | Unknown |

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
