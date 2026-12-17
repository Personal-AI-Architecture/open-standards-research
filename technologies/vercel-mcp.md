---
id: vercel-mcp
name: Vercel MCP
summary: Vercel's official MCP server, hosted by Vercel at `https://mcp.vercel.com` (remote, Streamable HTTP). It manages Vercel projects, deployments, domains and DNS, environment variables, logs, analytics and Sandboxes, and can deploy code. Sign-in is OAuth, and the AI gets the same access as the owner's Vercel account; the owner approves each connection. Clients connect either after Vercel reviews them or, with no review, by identifying themselves with a Client ID Metadata Document (CIMD). It
  shows deployments as an interactive card, possibly an MCP App (not confirmed) ([docs](https://vercel.com/docs/agent-resources/vercel-mcp), checked 2026-11-09).
categories:
- tools-connections
types:
- software
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Not stated; open-source status unknown. Use is under Vercel's AI Product Terms.
directory:
  section: alternatives
  terms: Vercel AI Product Terms
  steward: Vercel
  portability: Which tools require a Vercel account?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: tools-connections
  research_status: unknown
  braindrive_status: watching
  reason: 'A login-needing app from elsewhere, so Phase 3: the route for publishing the website to Vercel, with the Vercel login held by the local broker, not the app. A named test case in the Phase 2 top-50 app spike: it accepts a new sign-in client through CIMD, so BrainDrive should support CIMD as a client, and its deployment card is a real app from elsewhere with a screen. Its Sandboxes tools run code on Vercel''s cloud, not the owner''s machine, so they are not the Phase 2 sandbox. Building blocks
    4 and 17.'
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-mcp
- id: ref-1
  url: https://vercel.com/docs/agent-resources/vercel-mcp
---

# Vercel MCP

<!-- view -->
[tools-connections](../categories/tools-connections.md)

Vercel's official MCP server, hosted by Vercel at `https://mcp.vercel.com` (remote, Streamable HTTP). It manages Vercel projects, deployments, domains and DNS, environment variables, logs, analytics and Sandboxes, and can deploy code. Sign-in is OAuth, and the AI gets the same access as the owner's Vercel account; the owner approves each connection. Clients connect either after Vercel reviews them or, with no review, by identifying themselves with a Client ID Metadata Document (CIMD). It shows deployments as an interactive card, possibly an MCP App (not confirmed) ([docs](https://vercel.com/docs/agent-resources/vercel-mcp), checked 2026-11-09).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Vercel MCP](../technologies/vercel-mcp.md) | software | tools-connections | unknown | watching | Unknown |

**tools-connections** — A login-needing app from elsewhere, so Phase 3: the route for publishing the website to Vercel, with the Vercel login held by the local broker, not the app. A named test case in the Phase 2 top-50 app spike: it accepts a new sign-in client through CIMD, so BrainDrive should support CIMD as a client, and its deployment card is a real app from elsewhere with a screen. Its Sandboxes tools run code on Vercel's cloud, not the owner's machine, so they are not the Phase 2 sandbox. Building blocks 4 and 17.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-mcp) · [ref-1](https://vercel.com/docs/agent-resources/vercel-mcp)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Not stated; open-source status unknown. Use is under Vercel's AI Product Terms.

**Who's behind it.** Vercel.

**Original classification** — 3. If needed · Consider · BrainDrive phases 2 (spike), 3
