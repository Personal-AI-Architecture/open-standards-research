# Permissions & Security

How do I limit and audit what an agent can do?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [AuthZEN, OPA, Cedar and OpenFGA](../technologies/authzen-opa-cedar-and-openfga.md) | AuthZEN terms unknown, engines Apache-2.0 † | OpenID Foundation (AuthZEN) | Unknown | Can policy decisions survive an engine swap? |
| [MCP authorization](../technologies/mcp-authorization.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Can the owner reconnect through a new client? |
| [MCPB signing (.mcpb bundles)](../technologies/mcpb-signing-mcpb-bundles.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Will another host verify the bundle signature? |
| [OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)](../technologies/oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693.md) | IETF terms † | IETF | N/A | Does the next issuer preserve the requested scope? |
| [OAuth security best practice (RFC 9700)](../technologies/oauth-security-best-practice-rfc-9700.md) | IETF terms † | IETF | N/A | Which safeguards require provider support? |
| [SBOM formats (CycloneDX and SPDX)](../technologies/sbom-formats-cyclonedx-and-spdx.md) | CycloneDX Apache-2.0, SPDX unchecked † | OWASP and Ecma (CycloneDX) | N/A | Which fields survive format conversion? |
| [Selective Disclosure for JSON Web Tokens (SD-JWT)](../technologies/sd-jwt.md) | IETF Trust provisions | IETF | N/A | Can another verifier check just the result and tell the learner which identifiers remain visible? |
| [SLSA](../technologies/slsa.md) | Community Specification License 1.0 † | Linux Foundation | N/A | Can another builder produce equivalent evidence? |
| [SPIFFE, SPIRE and IETF WIMSE](../technologies/spiffe-spire-and-ietf-wimse.md) | Apache-2.0 (SPIFFE and SPIRE), IETF Trust terms (WIMSE draft) | SPIFFE and SPIRE projects (CNCF), IETF WIMSE working group | Yes | Can a new issuer preserve SPIFFE IDs and trust bundles without changes to the apps? |
| [The Update Framework (TUF)](../technologies/the-update-framework-tuf.md) | Community Specification License † | CNCF | N/A | Who controls the keys when the update host changes? |
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](../technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | IETF terms † | IETF | N/A | Can the owner revoke tokens after switching clients? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [AuthZEN, OPA, Cedar and OpenFGA](../technologies/authzen-opa-cedar-and-openfga.md) | protocol, software | permissions-security | unknown | candidate | Unknown |
| [MCP authorization](../technologies/mcp-authorization.md) | specification | tools-connections | unknown | candidate | Unknown |
| [MCPB signing (.mcpb bundles)](../technologies/mcpb-signing-mcpb-bundles.md) | specification | skills-plugins | unknown | candidate | Unknown |
| [OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)](../technologies/oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693.md) | standard | identity-authentication | unknown | candidate | Unknown |
| [OAuth security best practice (RFC 9700)](../technologies/oauth-security-best-practice-rfc-9700.md) | standard | identity-authentication | unknown | unknown | Unknown |
| [SBOM formats (CycloneDX and SPDX)](../technologies/sbom-formats-cyclonedx-and-spdx.md) | specification | permissions-security | unknown | candidate | Unknown |
| [Selective Disclosure for JSON Web Tokens (SD-JWT)](../technologies/sd-jwt.md) | standard | share-a-result | prototyped | watching | 2026-12-17 |
| [SLSA](../technologies/slsa.md) | specification, framework | permissions-security | unknown | candidate | Unknown |
| [SPIFFE, SPIRE and IETF WIMSE](../technologies/spiffe-spire-and-ietf-wimse.md) | standard, specification, software | agent-identity | researched | watching | 2026-12-22 |
| [The Update Framework (TUF)](../technologies/the-update-framework-tuf.md) | tool | permissions-security | unknown | candidate | Unknown |
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](../technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | standard | identity-authentication | unknown | candidate | Unknown |

</details>

## Emerging open specifications

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [in-toto](../technologies/in-toto.md) | Apache-2.0 (attestations) | CNCF | N/A | Can another verifier read the signed claim? |
| [Thou (Block)](../technologies/thou.md) | Apache-2.0 | Block | Yes | Will a second agent honor rejected memories and restrictions? |
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | IETF Trust provisions | Individual Internet-Draft authors | Partial | Will another service trust an identity provider the owner runs or chooses? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [in-toto](../technologies/in-toto.md) | specification | permissions-security | unknown | watching | Unknown |
| [Thou (Block)](../technologies/thou.md) | protocol | portable-personal-context | researched | watching | 2026-12-16 |
| [Thou (Block)](../technologies/thou.md) | protocol | standing-restrictions | researched | watching | 2026-12-16 |
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | specification, protocol | agent-identity | researched | candidate | 2026-12-22 |
| [Workload Authorization Grant (WAG)](../technologies/workload-authorization-grant-wag.md) | specification, protocol | permissions-security | researched | watching | 2026-12-22 |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | Moby Apache-2.0, Desktop separate † | Docker (Moby) | Unknown | Can another runtime run the same OCI image? |
| [just-secrets (Vercel Labs)](../technologies/just-secrets-vercel-labs.md) | MIT † | Vercel Labs | Unknown | What must be reconnected on a new device? |
| [Sigstore cosign](../technologies/sigstore-cosign.md) | Apache-2.0 | OpenSSF | Unknown | Can a new verifier check signatures offline? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | runtime | deployment | unknown | in-use | Unknown |
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | runtime | untrusted-code | unknown | candidate | Unknown |
| [just-secrets (Vercel Labs)](../technologies/just-secrets-vercel-labs.md) | tool | identity-authentication | unknown | candidate | Unknown |
| [Sigstore cosign](../technologies/sigstore-cosign.md) | tool | permissions-security | unknown | candidate | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [1Password](../technologies/1password.md) | Proprietary service, MIT SDKs † | 1Password | Unknown | Can you move secrets and access rules to another vault? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [1Password](../technologies/1password.md) | commercial-service | identity-authentication | unknown | candidate | Unknown |

</details>

## Pending classification

Mixed or incomplete evidence. These entries stay outside the open directory until reviewed.

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [npm package provenance](../technologies/npm-package-provenance.md) | Unknown | Unknown | Unknown | Which registries can verify the same build? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [npm package provenance](../technologies/npm-package-provenance.md) | tool | permissions-security | unknown | candidate | Unknown |

</details>
<!-- end -->
