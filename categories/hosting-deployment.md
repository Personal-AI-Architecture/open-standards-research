# Hosting & Deployment

Where can the owner run the system?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | Moby Apache-2.0, Desktop separate † | Docker (Moby) | Unknown | Can another runtime run the same OCI image? |
| [microsandbox](../technologies/microsandbox.md) | Apache-2.0 runtime, cloud separate † | Super Rad Company | Yes | Does the new server support KVM? |
| [Omnara](../technologies/omnara.md) | Apache-2.0 † | Omnara | Yes | Can the owner move the control plane to another server? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | runtime | deployment | unknown | in-use | Unknown |
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | runtime | untrusted-code | unknown | candidate | Unknown |
| [microsandbox](../technologies/microsandbox.md) | runtime | sandboxes-execution | unknown | candidate | Unknown |
| [Omnara](../technologies/omnara.md) | commercial-service | hosting-deployment | unknown | watching | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Claude Managed Agents](../technologies/claude-managed-agents.md) | Proprietary service † | Anthropic | Unknown | Can you move sessions to another provider? |
| [Cloudflare Tunnel](../technologies/cloudflare-tunnel.md) | Service terms unchecked † | Cloudflare | Unknown | Can you keep the same endpoints when changing tunnels? |
| [Tailscale remote access](../technologies/tailscale-remote-access.md) | Proprietary service, BSD clients in part † | Tailscale | Unknown | Can you replace the coordination service? |
| [Vercel AI Gateway](../technologies/vercel-ai-gateway.md) | Proprietary service † | Vercel | No | Can you retain model routing rules on another gateway? |
| [Vercel Sandbox](../technologies/vercel-sandbox.md) | Proprietary service, Apache-2.0 SDK † | Vercel | No | Can the same workload run on a different sandbox? |
| [Vercel Schedules (public beta)](../technologies/vercel-schedules-public-beta.md) | Proprietary service † | Vercel | Unknown | Can you export schedules and retry settings? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Claude Managed Agents](../technologies/claude-managed-agents.md) | commercial-service | agent-frameworks | unknown | set-aside | Unknown |
| [Cloudflare Tunnel](../technologies/cloudflare-tunnel.md) | commercial-service | hosting-deployment | unknown | candidate | Unknown |
| [Tailscale remote access](../technologies/tailscale-remote-access.md) | commercial-service | hosting-deployment | unknown | unknown | Unknown |
| [Vercel AI Gateway](../technologies/vercel-ai-gateway.md) | commercial-service | models-inference | unknown | candidate | Unknown |
| [Vercel Sandbox](../technologies/vercel-sandbox.md) | commercial-service | sandboxes-execution | unknown | candidate | Unknown |
| [Vercel Schedules (public beta)](../technologies/vercel-schedules-public-beta.md) | commercial-service | scheduling-workflows | unknown | candidate | Unknown |

</details>
<!-- end -->
