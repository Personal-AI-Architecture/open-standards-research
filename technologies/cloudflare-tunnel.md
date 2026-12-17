---
id: cloudflare-tunnel
name: Cloudflare Tunnel
summary: A service that lets a home server be reached from the internet through an outbound-only connection (`cloudflared`), with no open inbound ports. It needs a Cloudflare account. Cost and domain needs were not confirmed.
categories:
- hosting-deployment
types:
- commercial-service
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: To confirm before use.
directory:
  section: alternatives
  terms: Service terms unchecked
  steward: Cloudflare
  portability: Can you keep the same endpoints when changing tunnels?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: hosting-deployment
  research_status: unknown
  braindrive_status: candidate
  reason: Reachability for the Gateway, so cloud hosts such as claude.ai and ChatGPT can connect. The public address must serve the OAuth metadata and a stable HTTPS origin, and an internet-facing server needs audience checks, rate limits and TLS. Anthropic's MCP tunnels are a research preview for the Claude API only and do not help Claude Desktop or ChatGPT. Tailscale Funnel is covered under [Tailscale remote access](tailscale-remote-access.md). Building block 13. [docs](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#cloudflare-tunnel
- id: ref-1
  url: https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/
---

# Cloudflare Tunnel

<!-- view -->
[hosting-deployment](../categories/hosting-deployment.md)

A service that lets a home server be reached from the internet through an outbound-only connection (`cloudflared`), with no open inbound ports. It needs a Cloudflare account. Cost and domain needs were not confirmed.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Cloudflare Tunnel](../technologies/cloudflare-tunnel.md) | commercial-service | hosting-deployment | unknown | candidate | Unknown |

**hosting-deployment** — Reachability for the Gateway, so cloud hosts such as claude.ai and ChatGPT can connect. The public address must serve the OAuth metadata and a stable HTTPS origin, and an internet-facing server needs audience checks, rate limits and TLS. Anthropic's MCP tunnels are a research preview for the Claude API only and do not help Claude Desktop or ChatGPT. Tailscale Funnel is covered under [Tailscale remote access](tailscale-remote-access.md). Building block 13. [docs](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#cloudflare-tunnel) · [ref-1](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** To confirm before use.

**Who's behind it.** Cloudflare, a company ([docs](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
