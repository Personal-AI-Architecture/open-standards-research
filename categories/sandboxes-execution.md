# Sandboxes & Execution

How can I isolate third-party code?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | Moby Apache-2.0, Desktop separate † | Docker (Moby) | Unknown | Can another runtime run the same OCI image? |
| [microsandbox](../technologies/microsandbox.md) | Apache-2.0 runtime, cloud separate † | Super Rad Company | Yes | Does the new server support KVM? |
| [OpenAI Agents API and SDK](../technologies/openai-agents.md) | MIT Python SDK, API separate † | OpenAI | Unknown | Which features depend on hosted APIs? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | runtime | deployment | unknown | in-use | Unknown |
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | runtime | untrusted-code | unknown | candidate | Unknown |
| [microsandbox](../technologies/microsandbox.md) | runtime | sandboxes-execution | unknown | candidate | Unknown |
| [OpenAI Agents API and SDK](../technologies/openai-agents.md) | framework | agent-frameworks | compared | watching | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Vercel Sandbox](../technologies/vercel-sandbox.md) | Proprietary service, Apache-2.0 SDK † | Vercel | No | Can the same workload run on a different sandbox? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Vercel Sandbox](../technologies/vercel-sandbox.md) | commercial-service | sandboxes-execution | unknown | candidate | Unknown |

</details>
<!-- end -->
