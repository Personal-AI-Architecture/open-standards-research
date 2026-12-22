# Discovery & Distribution

How do I find, verify and install capabilities?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Agent Plugins 1.0](../technologies/agent-plugins-10.md) | CC BY 4.0 text, Apache-2.0 code † | Community steering committee | N/A | Which plugin features survive a host change? |
| [MCPB signing (.mcpb bundles)](../technologies/mcpb-signing-mcpb-bundles.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Will another host verify the bundle signature? |
| [SBOM formats (CycloneDX and SPDX)](../technologies/sbom-formats-cyclonedx-and-spdx.md) | CycloneDX Apache-2.0, SPDX unchecked † | OWASP and Ecma (CycloneDX) | N/A | Which fields survive format conversion? |
| [SLSA](../technologies/slsa.md) | Community Specification License 1.0 † | Linux Foundation | N/A | Can another builder produce equivalent evidence? |
| [The Update Framework (TUF)](../technologies/the-update-framework-tuf.md) | Community Specification License † | CNCF | N/A | Who controls the keys when the update host changes? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Agent Plugins 1.0](../technologies/agent-plugins-10.md) | specification | skills-plugins | unknown | unknown | Unknown |
| [MCPB signing (.mcpb bundles)](../technologies/mcpb-signing-mcpb-bundles.md) | specification | skills-plugins | unknown | candidate | Unknown |
| [SBOM formats (CycloneDX and SPDX)](../technologies/sbom-formats-cyclonedx-and-spdx.md) | specification | permissions-security | unknown | candidate | Unknown |
| [SLSA](../technologies/slsa.md) | specification, framework | permissions-security | unknown | candidate | Unknown |
| [The Update Framework (TUF)](../technologies/the-update-framework-tuf.md) | tool | permissions-security | unknown | candidate | Unknown |

</details>

## Emerging open specifications

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [in-toto](../technologies/in-toto.md) | Apache-2.0 (attestations) | CNCF | N/A | Can another verifier read the signed claim? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [in-toto](../technologies/in-toto.md) | specification | permissions-security | unknown | watching | Unknown |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [MCP Registry and tool listing standards](../technologies/mcp-registry-and-tool-listing-standards.md) | Registry Apache-2.0 and legacy MIT † | MCP project | Unknown | Can another registry serve the same listings? |
| [Sigstore cosign](../technologies/sigstore-cosign.md) | Apache-2.0 | OpenSSF | Unknown | Can a new verifier check signatures offline? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP Registry and tool listing standards](../technologies/mcp-registry-and-tool-listing-standards.md) | software | discovery-distribution | unknown | candidate | Unknown |
| [Sigstore cosign](../technologies/sigstore-cosign.md) | tool | permissions-security | unknown | candidate | Unknown |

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
