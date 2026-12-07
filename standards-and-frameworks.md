# Open Standards & Frameworks Research Catalog

> **Neutral community research — not a PAA mandate.**
>
> The **[Personal AI Architecture (PAA)](https://personalaiarchitecture.org)** does **not** adopt or mandate specific third-party open standards. Implementations choose which open standards fit their needs and integrate them behind **user-owned adapters** so no owner or builder is ever locked into a single protocol or vendor.
>
> This 94-entry catalog was compiled by the [BrainDrive](https://github.com/BrainDriveAI/BrainDrive) team while evaluating open standards, protocols, and open-source frameworks for a user-owned personal AI system. We are sharing it in public so builders across the open network can inspect our notes, challenge our conclusions, flag better emerging open protocols, and submit PRs to keep it current.

**How to participate:**
- **Debate & propose open standards:** [PAA GitHub Discussions](https://github.com/Personal-AI-Architecture/the-architecture/discussions)
- **Contribute corrections or new entries:** Open a Pull Request in this repository
- **Explore the blueprint:** [Personal AI Architecture (`the-architecture`)](https://github.com/Personal-AI-Architecture/the-architecture) · [PAA Blueprint Roadmap](https://github.com/Personal-AI-Architecture/the-architecture/blob/main/ROADMAP.md)

**Reading this catalog:**
- **License bias:** Permissive open-source licenses (MIT, Apache 2.0, CC-BY-4.0) are strongly preferred so ecosystems can fork and survive any vendor change. Copyleft or source-available licenses are flagged clearly.
- **Status tags** in the [At a glance](#at-a-glance) summary table reflect BrainDrive's working evaluation at the time of writing (*Use as is* · *Build from* · *Consider* · *Set aside*)—not PAA blueprint requirements.

---

## 1. Primary Open Standards Tested First

Initial open standards tested in working code by BrainDrive (behind user-owned adapters) as a PAA reference implementation.

### Agent Plugins 1.0

**What it is.** An open, vendor-neutral package format for Agent Skills and MCP servers: a `plugin.json`, a `skills/` folder and an `mcp.json`. Version 1.0.0 is published; 1.1.0 is a working draft. It covers only skills and MCP servers; distribution, installation, permissions, agents, hooks and credentials are left to each client.

**Where it could help us.** Gives an Expert one portable folder. BrainDrive-only content goes in an `ai.braindrive/` folder on top. Building blocks 16, 15 (and 2 in Phase 2).

**License.** Spec text is CC-BY-4.0 and code is Apache 2.0 ([site](https://agent-plugins.org), [spec](https://agent-plugins.org/specification)).

**Who's behind it.** A community-governed steering committee with core maintainers from Amazon, Cursor, Microsoft, OpenAI and Vercel; the lead maintainer is from Vercel. Not a foundation, and no single vendor may hold a majority of seats. Anthropic is not a maintainer ([governance](https://github.com/agentplugins/agent-plugins-spec/blob/main/GOVERNANCE.md), [maintainers](https://github.com/agentplugins/agent-plugins-spec/blob/main/MAINTAINERS.md), read 2026-11-06).

### Agent Skills

**What it is.** An open format for skills: a folder with a `SKILL.md` file, instructions and optional scripts. The spec is at agentskills.io, and Strands and Google ADK both load it (ADK support is experimental). It is a published standard that moved to open governance on 2026-11-04.

**Where it could help us.** Skills become standard folders inside a plugin, so BrainDrive does not invent its own. Building block 16.

**License.** Code is Apache 2.0 and documentation is CC-BY-4.0 ([repo](https://github.com/agentskills/agentskills)).

**Who's behind it.** Anthropic first made the format and released it as an open standard. Its governance, adopted 2026-11-04, sets it up as a Series of LF Projects, LLC (a Linux Foundation legal entity), with two lead maintainers ([README](https://github.com/agentskills/agentskills), [governance](https://github.com/agentskills/agentskills/blob/main/GOVERNANCE.md)).

### MCP (Model Context Protocol)

**What it is.** The open protocol for connecting tools and context to agents. The pack cites spec version 2026-07-28.

**Where it could help us.** One interface that agents and apps share. A remote MCP server in `mcp.json` is the agent interface. Building blocks 2, 4, 11.

**License.** New code and spec contributions are Apache 2.0 and docs are CC-BY-4.0. Older contributions whose authors have not agreed to relicense remain MIT ([repo](https://github.com/modelcontextprotocol/modelcontextprotocol)).

**Who's behind it.** Anthropic created it and donated it in December 2025 to the Agentic AI Foundation, a directed fund under the Linux Foundation, co-founded by Anthropic, Block and OpenAI ([MCP blog](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/blog/content/posts/2025-12-09-mcp-joins-agentic-ai-foundation.md), [governance](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/GOVERNANCE.md)).

### MCP Apps

**What it is.** An MCP extension for interactive UI from a tool. Its latest spec in the repo is dated 2026-01-26. The repo also ships the `@modelcontextprotocol/ext-apps` SDK, starter templates (React, Vue, Svelte, Preact, Solid, plain JavaScript) and a `create-mcp-app` scaffolder.

**Where it could help us.** The portable app-experience foundation: the same app can run in compatible hosts without a rebuild. It carries the app (screen and tools), not the place it runs and not the host's intelligence, so the host must supply a model and differences are recorded. Its SDK and templates are how apps with their own code are written. The two-host test is the 2a exit gate: the Goals and Plan board in BrainDrive and Claude Desktop (local, added by manual config, no Gateway). Cloud hosts need the Gateway, a separate line, reached by a secure tunnel or hosted path (no tunnel product is chosen). Claude Desktop reaches a local MCP server through a desktop extension (an `.mcpb` bundle, maker and license to confirm) or a manual `claude_desktop_config.json` entry; Anthropic's pages disagree on whether the extension directory is deprecated, so the 2b setup guide re-checks it. An app the owner already uses elsewhere (an app from elsewhere, Phase 3) can be connected by its address. 2a blocks every outside address; declared-address approval arrives in Phase 3, with apps from elsewhere. Building blocks 2, 17, 19. [repo](https://github.com/modelcontextprotocol/ext-apps)

**License.** Same transition as MCP: new contributions Apache 2.0, older ones still MIT, so check the exact revision ([repo](https://github.com/modelcontextprotocol/ext-apps)).

**Who's behind it.** The MCP project, an official part of Model Context Protocol (see MCP above) ([repo](https://github.com/modelcontextprotocol/ext-apps)).

### Open Agent Spec (Oracle)

**What it is.** Oracle's declarative format for agents and flows, with a Python implementation (PyAgentSpec) and adapters such as LangGraph and AutoGen loaders. Oracle calls it experimental.

**Where it could help us.** An export format other tools can read. Building block 16. [repo](https://github.com/oracle/agent-spec)

**License.** Apache 2.0 ([repo](https://github.com/oracle/agent-spec)).

**Who's behind it.** Oracle ([repo](https://github.com/oracle/agent-spec)).

### Docker (with OCI and sandbox providers)

**What it is.** Containers. Docker Engine's open source is the Moby project. The OCI image spec sets the image format, and Dev Containers sets how a container becomes a dev environment.

**Where it could help us.** BrainDrive already runs in Docker as well as on the desktop, so Docker is where we start; whether it alone is a strong enough sandbox for other people's code in 2b is still to evaluate. Packages workers, runs a self-host route, and is the packaging for hosted exit. As a sandbox it covers packaged apps with code of their own (other than our default apps), with no internet by default. Screen-only apps and apps from elsewhere do not run in it. Building blocks 3, 13.

**License.** Moby (Docker Engine upstream) is Apache 2.0 ([repo](https://github.com/moby/moby)). The OCI image spec is Apache 2.0 ([repo](https://github.com/opencontainers/image-spec)). The Dev Containers spec is CC-BY-4.0 ([repo](https://github.com/devcontainers/spec)). Docker Desktop is not described as open source; it is free for personal use and for companies under 250 employees and $10M revenue, and paid above that ([Docker docs](https://docs.docker.com/subscription/desktop-license/)). Sandbox providers: not covered here.

**Who's behind it.** Docker created Moby and uses it as the upstream for its product; it earns from Docker Desktop subscriptions for larger organizations. OCI works under the Linux Foundation ([site](https://opencontainers.org/about/overview/)). The Dev Containers spec is copyrighted by Microsoft ([repo](https://github.com/devcontainers/spec)).

### Tailscale remote access

**What it is.** A private network tool. It shipped in BrainDrive in July 2026 (PR #254).

**Where it could help us.** Reach your own BrainDrive from anywhere before any hosting exists. Building blocks 13, 12. Phase 2 use: Tailscale Funnel could make the Gateway reachable from the internet, but it is in beta and has limits: only `*.ts.net` names, ports 443, 8443 and 10000, TLS only, fixed bandwidth limits that cannot be changed, and a `funnel` setting in the policy 

**License.** Proprietary service. The daemon and CLI are open source under BSD-3-Clause; some GUI apps are not open source, and the coordination server is not confirmed ([repo](https://github.com/tailscale/tailscale)).

**Who's behind it.** Tailscale, a company. It earns money from per-user paid plans, with a free Personal plan ([pricing](https://tailscale.com/pricing)).

### Stripe (payments, Billing, Meters and credit grants)

**What it is.** Payments, subscriptions, tax, invoices, refunds and a customer portal, with Meters for usage and credit grants for prepaid credits. BrainDrive already takes payments through Stripe.

**Where it could help us.** Covers money movement and managed hosting subscriptions. Its basic credit grants reconcile only at invoice time and let a customer go past their balance, so they do not meet the Billing spec's reserve-before-run rule on their own. Building block 14.

**License.** Proprietary hosted service; its SDKs are MIT ([stripe-node](https://github.com/stripe/stripe-node)).

**Who's behind it.** Stripe. Billing costs 0.7% of billing volume on pay-as-you-go, plus card fees ([pricing](https://stripe.com/billing/pricing)). Stripe announced it is acquiring OpenRouter, which BrainDrive Models uses (OpenRouter post, 2026-08-19; closing not confirmed).

### OAuth for native apps (RFC 8252)

**What it is.** The IETF best-practice guide (BCP 212) for OAuth 2.0 in native apps: use the system browser, not an embedded view, and redirect back to the app.

**Where it could help us.** Guidance the broker follows for desktop installs. A desktop install cannot protect a shared confidential secret, so none ships in it. The guide treats this and RFC 9700 as required guidance. Provider requirements are still checked case by case. Building blocks 4, 12. [RFC page](https://www.rfc-editor.org/info/rfc8252)

**License.** An IETF RFC. Copyright is held by the IETF Trust and the authors under the IETF legal provisions (RFC 9700 uses the same terms; this page not rechecked for 8252).

**Who's behind it.** The Internet Engineering Task Force (IETF) ([RFC page](https://www.rfc-editor.org/info/rfc8252)).

### OAuth security best practice (RFC 9700)

**What it is.** The IETF best-practice guide for OAuth 2.0 security, published as BCP 240.

**Where it could help us.** Guidance the broker follows: safe flows for connections, with no confidential shared secret in desktop installs. Tokens are tied to the client and machine, so they do not move with an agent. Building blocks 4, 12.

**License.** An IETF RFC. Copyright is held by the IETF Trust and the authors under the IETF legal provisions, and code parts must carry the Revised BSD License text ([RFC page](https://www.rfc-editor.org/info/rfc9700)).

**Who's behind it.** The Internet Engineering Task Force (IETF) ([RFC page](https://www.rfc-editor.org/info/rfc9700)).

## 2. Leading candidates, decided by sizing

The ones most likely to be used, grouped by what they do, in the order of the phase that first needs them.

### Compatibility with other AI tools (Phase 1)

#### Claude plugin manifest

**What it is.** A `.claude-plugin/plugin.json` file that lets a plugin folder open in Claude Code. Only `name` is required, and the manifest itself is optional.

**Where it could help us.** An optional matching manifest so the same Expert package opens in Claude. Building blocks 16, 15.

**License.** Not confirmed. The plugin reference does not state a license for the format itself ([docs](https://code.claude.com/docs/en/plugins-reference)).

**Who's behind it.** Anthropic, as part of Claude Code ([docs](https://code.claude.com/docs/en/plugins-reference)).

### Owner storage (Phases 1 and 5)

#### SQLite

**What it is.** A single-file, cross-platform database with ACID transactions and an enduring open format (per Codex review 2026-11-07).

**Where it could help us.** A default owner store for manifests, claims and indexes, with files staying canonical where appropriate. Building block 5. [about](https://sqlite.org/about.html)

**License.** Public domain ([about](https://sqlite.org/about.html), per Codex review 2026-11-07).

**Who's behind it.** SQLite and Hwaci ([about](https://sqlite.org/about.html)).

### Sandboxes (Phase 2, reused by later phases)

#### Vercel Sandbox

**What it is.** Vercel's isolated Linux microVMs on Firecracker. The open repo is the SDK and CLI only, and the Firecracker backend is Vercel-managed. Not a self-hostable control plane.

**Where it could help us.** Safe place to run generated code, and a managed option for packaged apps with code of their own. Screen-only apps and apps from elsewhere do not need it. Building block 3. [repo](https://github.com/vercel/sandbox)

**License.** The SDK and CLI repo is Apache 2.0; the hosted sandbox is a proprietary service ([repo](https://github.com/vercel/sandbox)).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/sandbox)).

#### microsandbox

**What it is.** A microVM sandbox (8k stars) that Eve supports for self-hosting. It needs KVM, so a dedicated server is safe and a cloud VPS is unverified. The cloud service is in private beta at $49 to $299 a month.

**Where it could help us.** A self-host sandbox for per-session isolation, and a self-hosted option for packaged apps with code of their own. Screen-only apps and apps from elsewhere do not need it. Building block 3. [repo](https://github.com/superradcompany/microsandbox)

**License.** Apache 2.0 ([repo](https://github.com/superradcompany/microsandbox)). The cloud service is a paid proprietary service.

**Who's behind it.** Super Rad Company ([repo](https://github.com/superradcompany/microsandbox)). Its cloud service is how it charges, per the pricing in this entry.

### Model access (Phase 2)

#### Vercel AI Gateway

**What it is.** Vercel's hosted service that routes model requests to many providers, with bring-your-own-key support ([docs](https://vercel.com/docs/ai-gateway)).

**Where it could help us.** Optional hosted model routing for block 19. A local client can call it, but that does not make it self-hosted. It is not automatically better than BrainDrive's existing routes (BrainDrive Models, OpenRouter, Ollama). Never silently change provider, privacy or spending terms; local-only data never falls back to it. Its budgets are an extra guard, not the whole task allowance. Building blocks 19, 14. [docs](https://vercel.com/docs/ai-gateway)

**License.** Proprietary hosted service ([docs](https://vercel.com/docs/ai-gateway)). SDK license not rechecked.

**Who's behind it.** Vercel ([docs](https://vercel.com/docs/ai-gateway)).

### Interfaces and discovery (Phase 2)

#### MCP-UI

**What it is.** An open-source kit for showing MCP UI resources in a host, which the MCP Apps documentation points to as a host-side option. Named in the (2026-11-09); not yet evaluated by us.

**Where it could help us.** A possibly faster start on the hosting side of Phase 2 milestone 2a than building every host piece ourselves, as long as it stays close to the MCP Apps spec. Building block 17.

**License.** To confirm before use.

**Who's behind it.** An open-source community project; maintainers to confirm before use.

#### AG-UI

**What it is.** A protocol that streams agent events to a frontend. Packages are at 1.0.1.

**Where it could help us.** A possible shortcut for channels and mobile. Building block 17.

**License.** MIT ([repo](https://github.com/ag-ui-protocol/ag-ui)).

**Who's behind it.** CopilotKit, a company; the repo's license badge and contribution links point to it. How it earns money is not stated ([repo](https://github.com/ag-ui-protocol/ag-ui)).

#### A2UI (Google)

**What it is.** An open standard for agents to describe screens as JSON built only from a catalog of approved parts that the host keeps and draws itself, so nothing generated runs as code. Built for models to generate a piece at a time. Checked 2026-11-09: spec v1.0 is current (updated 2026-06-08); SDKs are pre-1.0 (a2ui-core 0.5.0); published renderers for Lit, Angular and React, with Flutter and SwiftUI listed but not yet published; about 17k stars, very active. The basic catalog has 17 parts (Row, Column, List, Text, Image, Icon, Video, Divider, Button, TextField, CheckBox, Slider, DateTimeInput, ChoicePicker, Card, Modal, Tabs), with custom catalogs as the extension path; no table, chart, form container, board, rich text editor or diff view. Data binds by JSON Pointer; actions either send an event to the agent or run a catalog function on the renderer. Its MCP Apps guide renders A2UI inside an MCP App, with clicks forwarded to the server as tool calls (the sample uses the older v0.8 messages) ([components](https://a2ui.org/reference/components/), [v1.0 spec](https://a2ui.org/specification/v1.0-a2ui/), [MCP Apps guide](https://a2ui.org/guides/a2ui-in-mcp-apps)).

**Where it could help us.** An optional screen-generation choice that can be bundled inside a portable MCP App ([A2UI guide](https://a2ui.org/guides/a2ui-in-mcp-apps/)). It does not replace MCP Apps. We may use one, both or neither; to evaluate before 2b is sized. It keeps its role for screen-only apps built without code in 2b: the package carries the description plus a standard screen, and BrainDrive supplies the approved parts and the registered Memory-tools server. Building block 17. [repo](https://github.com/a2ui-project/a2ui), [CopilotKit integration](https://docs.copilotkit.ai/adk/generative-ui/a2ui)

**License.** Apache-2.0 (confirmed 2026-11-09). Spec v1.0; SDKs pre-1.0.

**Who's behind it.** Google, now in the a2ui-project organization on GitHub, with CopilotKit as a launch partner; Flutter's GenUI SDK uses it ([repo](https://github.com/a2ui-project/a2ui)).

#### json-render (Vercel Labs)

**What it is.** A generative UI library: developers define approved parts and actions with Zod, and the model outputs JSON limited to them, streamed and drawn by a renderer. Checked 2026-11-09: version 0.22.0 (2026-11-04, pre-1.0, moving fast); about 19.5k stars. Renderers for React, Vue, Svelte, Solid and React Native, plus PDF, email, image and chat-card outputs. The shadcn/ui preset has 36 parts, including Card, Stack, Grid, Tabs, Accordion, Dialog, Drawer, Table, Badge, Alert, Progress and the usual inputs (Input, Textarea, Select, Checkbox, Radio, Switch, Slider); no chart, board, calendar or date picker, rich text editor or diff view. Data binds to state by JSON Pointer, with two-way binding for inputs; actions are declared in the catalog and handled in the host. A `@json-render/mcp` package is described as MCP Apps integration for Claude, ChatGPT, Cursor and VS Code (details unverified) ([repo](https://github.com/vercel-labs/json-render), [shadcn preset](https://github.com/vercel-labs/json-render/tree/main/packages/shadcn), [data binding](https://json-render.dev/docs/data-binding)).

**Where it could help us.** An optional rendering choice that can be bundled inside a portable MCP App; it does not replace MCP Apps. The alternative to A2UI for screen-only apps, tested with the same app; we may use one, both or neither, to evaluate before 2b is sized. Built for one app's own catalog rather than across agents. Building block 17. [InfoQ write-up](https://infoq.com/news/2026/03/vercel-json-render)

**License.** Apache 2.0 (confirmed 2026-11-09).

**Who's behind it.** Vercel Labs, Vercel's open-source arm, funded by Vercel's hosting business.

#### AI SDK UI (Vercel)

**What it is.** The chat and streaming UI part of Vercel's AI SDK.

**Where it could help us.** Optional for BrainDrive's own chat. Per the 2026-11-08 guide, using it only in the host's chat improves BrainDrive but is not app portability, because those screens do not travel with the owner. Building block 17. [repo](https://github.com/vercel/ai)

**License.** Apache 2.0, as part of the AI SDK repo ([repo](https://github.com/vercel/ai), read 2026-11-09).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/ai)).

#### Chat SDK (Vercel)

**What it is.** A Vercel library for bots on Slack, Teams, Google Chat, Discord, Telegram, GitHub, Linear and WhatsApp. It is not tied to Vercel hosting.

**Where it could help us.** One way to deliver to many channels. Building block 17. [repo](https://github.com/vercel/chat)

**License.** MIT ([repo](https://github.com/vercel/chat)).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/chat)).

#### MCP Registry and tool listing standards

**What it is.** The official registry for MCP servers, plus the other open formats for listing tools. The registry launched in preview in September 2025 and its API has been frozen at v0.1.

**Where it could help us.** What a store needs for discovery already exists. Phase 2 note: the registry is in preview, proves who owns a namespace, hands code scanning to npm, PyPI and Docker Hub, and does no signing or checksums itself. It lists public servers only, so it does not check a screen's integrity. Building blocks 15, 2.

**License.** MCP Registry: the same Apache 2.0 and MIT transition as MCP ([repo](https://github.com/modelcontextprotocol/registry)). The other listing standards: not confirmed, since the entry does not name them.

**Who's behind it.** MCP Registry: the Model Context Protocol project, a community-driven registry ([repo](https://github.com/modelcontextprotocol/registry)). The other listing standards: not confirmed.

### Reaching Your Memory from other hosts (Phase 2)

#### MCP SDKs (TypeScript and Python)

**What it is.** The official software kits for building MCP servers. Tier 1 SDKs include TypeScript and Python. The latest releases read were TypeScript v2.4.0 (2026-10-23) and Python v2.3.0 (2026-10-02).

**Where it could help us.** The base for the Memory-tools server. BrainDrive's first-party Memory MCP service on `dev` is already built on the official SDK, and Phase 2 extends it; no outside server fits better. Building blocks 2, 17. [SDK list](https://modelcontextprotocol.io/docs/sdk)

**License.** To confirm before use.

**Who's behind it.** The MCP project ([TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk), [Python SDK](https://github.com/modelcontextprotocol/python-sdk)).

#### MCP reference servers (Filesystem and Git)

**What it is.** Two official example servers. Filesystem reads, lists, searches by file name, writes and edits files, with allowed folders, a `--read-only` flag and an edit preview (`dryRun`). Git has 14 tools such as status, diff, commit and log. Neither has per-file restore, and Filesystem has no content search.

**Where it could help us.** Tool shapes to borrow for the Memory-tools server: folder limits, edit with preview, read-only mode and history tools. We copy the design, not the servers. Building blocks 2, 17. [repo](https://github.com/modelcontextprotocol/servers)

**License.** Apache-2.0 for new code, MIT for older code ([repo](https://github.com/modelcontextprotocol/servers)).

**Who's behind it.** The MCP steering group ([repo](https://github.com/modelcontextprotocol/servers)).

#### agentgateway

**What it is.** An open-source gateway for MCP. It handles OAuth and JWT sign-in, tool-level rules written in CEL, per-target policies and OpenTelemetry. Rate limiting is not confirmed on the MCP docs page. The release version was not confirmed.

**Where it could help us.** A candidate for the internet-facing Gateway. It could supply sign-in, tool filtering and telemetry, at the cost of a second process in front of the server. Per-host rules need it to tell hosts apart by token or client ID. To evaluate before building. Building blocks 12, 13. [docs](https://agentgateway.dev/docs/standalone/latest/mcp/)

**License.** Apache-2.0 ([repo](https://github.com/agentgateway/agentgateway)).

**Who's behind it.** A Linux Foundation project ([repo](https://github.com/agentgateway/agentgateway)).

#### Docker MCP Gateway

**What it is.** An open-source gateway that runs MCP servers as containers behind one endpoint, with per-profile tool lists and call tracing. Rate limiting and audit are not confirmed.

**Where it could help us.** A candidate for the internet-facing Gateway. It is built around containers, which adds weight for a single-owner install. To evaluate before building. Building blocks 12, 13. [repo](https://github.com/docker/mcp-gateway)

**License.** MIT ([repo](https://github.com/docker/mcp-gateway)).

**Who's behind it.** Docker ([repo](https://github.com/docker/mcp-gateway)).

#### Cloudflare Tunnel

**What it is.** A service that lets a home server be reached from the internet through an outbound-only connection (`cloudflared`), with no open inbound ports. It needs a Cloudflare account. Cost and domain needs were not confirmed.

**Where it could help us.** Reachability for the Gateway, so cloud hosts such as claude.ai and ChatGPT can connect. The public address must serve the OAuth metadata and a stable HTTPS origin, and an internet-facing server needs audience checks, rate limits and TLS. Anthropic's MCP tunnels are a research preview for the Claude API only and do not help Claude Desktop or ChatGPT. Tailscale Funnel is covered under [Tailscale remote access](#tailscale-remote-access). Building block 13. [docs](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)

**License.** To confirm before use.

**Who's behind it.** Cloudflare, a company ([docs](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)).

#### Token revocation (RFC 7009) and DPoP (RFC 9449)

**What it is.** Two IETF standards for access tokens. RFC 7009 lets a client revoke a token. RFC 9449 (DPoP) ties a token to the client's key, with replay checks. The MCP spec does not require either, and DPoP is not in the listed MCP extensions.

**Where it could help us.** Revocation could back the Gateway's access grants, if the sign-in server offers the endpoint. DPoP is optional hardening. No host support for DPoP was found. Building block 12. [RFC 7009](https://datatracker.ietf.org/doc/html/rfc7009), [RFC 9449](https://datatracker.ietf.org/doc/html/rfc9449)

**License.** Open IETF standards, free to implement; software licenses depend on the library used.

**Who's behind it.** The IETF. Both are Proposed Standards.

### Supply chain and the activity record (Phase 2)

#### Sigstore cosign

**What it is.** A signing tool from the Sigstore project. Keyless signing ties a signature to a sign-in identity and records it in a public log (Fulcio and Rekor). Offline or private use is not covered on the page read.

**Where it could help us.** Signing our own release files, with no keys to manage. The app could check the signature, or a pinned hash list, before it loads a built-in screen. Building block 13. [overview](https://docs.sigstore.dev/about/overview/)

**License.** To confirm before use.

**Who's behind it.** Sigstore, under the OpenSSF and the Linux Foundation ([overview](https://docs.sigstore.dev/about/overview/)).

#### npm package provenance

**What it is.** A feature of `npm publish --provenance`, run from GitHub Actions or GitLab CI (npm CLI 9.5.0 or later, public `repository` field). Entries go to a public log. Anyone can check with `npm audit signatures`.

**Where it could help us.** Shows where any npm package we publish was built. Building block 13. [docs](https://docs.npmjs.com/generating-provenance-statements)

**License.** To confirm before use.

**Who's behind it.** Not confirmed in the note; it is an npm feature.

#### SBOM formats (CycloneDX and SPDX)

**What it is.** Two standard formats for listing what is inside a piece of software. CycloneDX 1.7 was released on 21 October 2025 and is standard ECMA-424. SPDX 3.0 is the other; its ISO/IEC 5962:2021 number covers SPDX 2.x, and is unverified for 3.0. Tools that generate them (such as Syft and cdxgen) were not researched.

**Where it could help us.** A list of package contents to publish with each release. Pick one format. Building block 13. [CycloneDX](https://github.com/CycloneDX/specification), [SPDX](https://spdx.dev/use/specifications/)

**License.** CycloneDX: Apache-2.0. SPDX: to confirm before use.

**Who's behind it.** CycloneDX: OWASP and Ecma TC54. SPDX: not confirmed.

#### SLSA

**What it is.** A framework of build-security levels. The current version is 1.2; the v1.1 page is marked Retired. It is a checklist, not software.

**Where it could help us.** Use as a checklist for our release builds. Defer reaching specific levels until there is a public update channel or other publishers. Building block 13. [spec](https://slsa.dev/spec/v1.1/)

**License.** Community Specification License 1.0.

**Who's behind it.** The Linux Foundation ([spec](https://slsa.dev/spec/v1.1/)).

#### MCPB signing (.mcpb bundles)

**What it is.** A zip bundle with a manifest, used for desktop extensions. `mcpb sign` adds a PKCS#7 signature (needs an X.509 certificate and key). `mcpb verify` reports validity, issuer and a self-signed warning. The docs do not say which signers to trust, and the manifest has no checksum or signing fields.

**Where it could help us.** A ready package format and signing tool for shared packages. The trust policy stays ours: show the owner a plain-language permission review at install, and treat a self-signed bundle as an unverified publisher. Building blocks 13, 15. [CLI](https://github.com/modelcontextprotocol/mcpb/blob/main/CLI.md), [manifest](https://github.com/modelcontextprotocol/mcpb/blob/main/MANIFEST.md)

**License.** Apache-2.0 for new contributions, MIT for existing code.

**Who's behind it.** The MCP project ([repo](https://github.com/modelcontextprotocol/mcpb)).

### Connections, logins and permissions (Phase 3)

#### MCP authorization

**What it is.** The part of the MCP spec that covers how a client signs in to a remote MCP server.

**Where it could help us.** Sign-in flow for remote MCP servers. Two ways a server can accept a new client such as BrainDrive without review are DCR (dynamic client registration) and CIMD (client ID metadata documents); not every server turns them on, and BrainDrive should support CIMD as a client for Phase 3 sign-in to apps from elsewhere. Phase 2 use: The per-host grant and the Gateway's access grants. The current spec (2026-07-28) has remote servers publish protected resource metadata (RFC 9728), use OAuth 2.1 with PKCE, bind each token to one server with resource indicators (RFC 8707), and register hosts with Client ID Metadata Documents. The spec says local stdio servers should not use it, so a per-host grant for a local server is our own design. Building blocks 2, 4, 12.

**License.** Same as the MCP spec: Apache 2.0 for new contributions, MIT for older ones ([repo](https://github.com/modelcontextprotocol/modelcontextprotocol)).

**Who's behind it.** The MCP project, under the Agentic AI Foundation at the Linux Foundation (see MCP above).

#### Nango

**What it is.** A connection manager for OAuth and API keys. Free self-hosting has fewer features than Nango Cloud.

**Where it could help us.** Handles refresh and credential storage for connections. It is the self-hostable comparison for the Connections service token backend, against Vercel Connect. Per the 2026-11-08 guide, check edition, licensing, deployment, registered-app coverage and independent owner access before relying on it. Building block 4. [repo](https://github.com/NangoHQ/nango)

**License.** Elastic License 2.0, which bars offering a hosted service built on much of its function. Gated on a license review for hosting ([repo](https://github.com/NangoHQ/nango)). Nango Cloud is a paid service.

**Who's behind it.** Nango, a company. It earns money from Nango Cloud and managed self-hosting plans ([repo](https://github.com/NangoHQ/nango)).

#### Vercel Connect

**What it is.** A Vercel runtime credential broker, GA 2026-08-25, with 100+ preset connectors and a directory of 1,000+ managed, preset and experimental providers ([GA details](https://vercel.com/changelog/vercel-connect-ga), per Codex review 2026-11-07). The token backend is Vercel's. It is not sold as a white-label service. With Vercel-managed apps, the consent screen shows Vercel's client. With our own client ID the consent screen shows our brand, but the callback is connect.vercel.com. The managed list is Slack, GitHub, Linear, Microsoft, Snowflake and Salesforce, with no Google. Callers must be Vercel-linked projects, so a desktop app would need a Vercel team token and Connect is usable only behind our own hosted service. Vercel's service terms bar routing non-public personal (financial) information, health information and cardholder data through it without Vercel's written approval. Token export is not stated. Pro costs $3 per 1,000 token requests ([docs](https://vercel.com/docs/connect), [pricing](https://vercel.com/docs/connect/pricing), [connectors](https://vercel.com/docs/connect/concepts/connectors), [tokens](https://vercel.com/docs/connect/concepts/tokens), [providers](https://vercel.com/docs/connect/providers), [service terms](https://vercel.com/legal/service-terms#connect), checked 2026-11-09).

**Where it could help us.** A candidate token backend behind the BrainDrive Connections service, with our own registrations. It is not the service itself and not a way to skip our registrations. A model for how the host holds credentials so sandboxes never keep them. Before relying on it: confirm customer-facing use and financial data with Vercel, and compare with Nango, which can be self-hosted. Building blocks 4, 12.

**License.** Proprietary service. The SDK is Apache 2.0 per the Library notes (not rechecked).

**Who's behind it.** Vercel.

#### AuthZEN, OPA, Cedar and OpenFGA

**What it is.** AuthZEN 1.0 is a Final OpenID spec (January 2026) for asking "is this allowed". OPA, Cedar and OpenFGA are engines that answer. They are alternatives, not a set of three.

**Where it could help us.** Decision machinery for permissions. Building block 6.

**License.** AuthZEN: spec license not confirmed. OPA, Cedar and OpenFGA: Apache 2.0 ([OPA](https://github.com/open-policy-agent/opa), [Cedar](https://github.com/cedar-policy/cedar), [OpenFGA](https://github.com/openfga/openfga)).

**Who's behind it.** AuthZEN: the OpenID Foundation's AuthZEN working group, with editors from Aserto, Axiomatics and SGNL ([spec](https://openid.net/specs/authorization-api-1_0.html)). OPA: a CNCF graduated project ([repo](https://github.com/open-policy-agent/opa)). Cedar: a CNCF Sandbox project, built at AWS and used in AWS products ([repo](https://github.com/cedar-policy/cedar/blob/main/self-assessment.md)). OpenFGA: a CNCF incubating project, used in production by Auth0 FGA ([repo](https://github.com/openfga/openfga)).

#### OIDC (OpenID Connect)

**What it is.** The standard for signing users in. It proves who a user is, not what an agent may do. Core 1.0 is Final (errata set 2, December 2023).

**Where it could help us.** User sign-in for a hosted service. Building block 12.

**License.** Not confirmed. The pages read did not show a license or IPR notice ([spec](https://openid.net/specs/openid-connect-core-1_0.html)).

**Who's behind it.** The OpenID Foundation ([site](https://openid.net/developers/how-connect-works/)).

#### OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)

**What it is.** Two IETF standards. RFC 9396 adds structured `authorization_details` for fine-grained actions, resources and amounts. RFC 8693 lets a holder exchange a credential for a narrower, short-lived delegated token (per Codex review 2026-11-07).

**Where it could help us.** RFC 9396 maps to approval cards and broker policy; RFC 8693 fits only when the broker does the exchange and the service call, so tokens never reach agents. Building blocks 4, 6. [RFC 9396](https://datatracker.ietf.org/doc/html/rfc9396), [RFC 8693](https://datatracker.ietf.org/doc/rfc8693/)

**License.** IETF Trust and BCP 78; extracted code Revised BSD ([RFC 9396](https://datatracker.ietf.org/doc/html/rfc9396), [RFC 8693](https://datatracker.ietf.org/doc/rfc8693/), per Codex review 2026-11-07).

**Who's behind it.** The IETF ([RFC 9396](https://datatracker.ietf.org/doc/html/rfc9396), [RFC 8693](https://datatracker.ietf.org/doc/rfc8693/)).

#### WebAuthn Level 3 (passkeys)

**What it is.** An August 2026 W3C Recommendation for passkeys and locally approved public-key sign-in (per Codex review 2026-11-07).

**Where it could help us.** Desktop unlock and hosted owner sign-in without making Vercel identity canonical. Building block 12. [spec](https://www.w3.org/TR/webauthn-3/)

**License.** W3C Recommendation with royalty-free patent commitments ([spec](https://www.w3.org/TR/webauthn-3/), per Codex review 2026-11-07).

**Who's behind it.** The W3C ([spec](https://www.w3.org/TR/webauthn-3/)).

#### just-secrets (Vercel Labs)

**What it is.** Native OS secret storage for Node on macOS, Windows and Linux (per Codex review 2026-11-07).

**Where it could help us.** Keychain storage inside the desktop broker; agents never receive raw values. Building block 4. [repo](https://github.com/vercel-labs/just-secrets)

**License.** MIT ([repo](https://github.com/vercel-labs/just-secrets), per Codex review 2026-11-07).

**Who's behind it.** Vercel Labs ([repo](https://github.com/vercel-labs/just-secrets)).

#### 1Password

**What it is.** A commercial password and secrets manager with developer tools, including SDKs and a CLI for reading secrets in code.

**Where it could help us.** A candidate for credential storage and controlled use by the local broker, so the model and untrusted code never see raw values. It has not been verified as an end-to-end OAuth broker for any provider's consent, refresh and revocation. Building block 4. [developer docs](https://developer.1password.com/docs/sdks/)

**License.** Proprietary service. Its JavaScript and Go SDKs are MIT ([JavaScript SDK](https://github.com/1Password/onepassword-sdk-js), [Go SDK](https://github.com/1Password/onepassword-sdk-go), read 2026-11-09). Other products not rechecked.

**Who's behind it.** 1Password, a private company that earns from subscriptions (not rechecked).

#### The Update Framework (TUF)

**What it is.** A specification for securing software updates against rollback and repository compromise. The review gives the current spec as 1.0.37 (per Codex review 2026-11-07).

**Where it could help us.** Securing desktop, plugin and self-host image updates. Phase 2 note: heavy to run, so defer it until there is a public update channel or other publishers. Building block 13. [spec](https://theupdateframework.github.io/specification/latest/)

**License.** Community Specification License; implementations such as Python TUF are Apache-2.0 ([spec](https://theupdateframework.github.io/specification/latest/), per Codex review 2026-11-07).

**Who's behind it.** A CNCF graduated project ([spec](https://theupdateframework.github.io/specification/latest/), per Codex review 2026-11-07).

### Billing and metering (Phases 3 and 5)

#### Metronome (Stripe usage-based billing)

**What it is.** Stripe's real-time usage billing: prepaid drawdown, dimensional pricing and LLM token billing (public preview).

**Where it could help us.** The Stripe-native way to get real-time credit drawdown and token billing with a markup. Building block 14.

**License.** Proprietary. Pricing not confirmed; sales-gated.

**Who's behind it.** Stripe, which now owns Metronome ([Stripe compare page](https://docs.stripe.com/billing/subscriptions/usage-based/compare-metronome)).

#### OpenMeter

**What it is.** Open metering and billing for AI and API products: usage events, per-customer totals, credit balances and invoices. Beta.

**Where it could help us.** An open metering and credit layer on top of Stripe, if a spike shows it meets the reservation rules. Building block 14. [repo](https://github.com/openmeterio/openmeter).

**License.** Apache 2.0.

**Who's behind it.** Branded "OpenMeter by Kong"; the terms of Kong's involvement are not confirmed ([openmeter.io](https://openmeter.io)).

#### Lago

**What it is.** Open usage-based billing with metering, subscriptions, invoices, wallets and prepaid credits. Active, about weekly releases.

**Where it could help us.** The fuller open option, but its real-time wallet balance, the piece our spec needs, is a paid Premium feature. Building block 14. [repo](https://github.com/getlago/lago).

**License.** AGPL-3.0 for the platform; SDKs and MCP server are MIT. Fine if only BrainDrive hosts it, a poor fit to ship inside owner installs.

**Who's behind it.** Lago, which also sells a hosted Cloud and Premium features ([pricing](https://getlago.com/pricing)). Funding not confirmed.

### Agent frameworks (Phase 5)

#### Eve

**What it is.** Vercel's filesystem-first agent framework in TypeScript. It is beta, and its docs warn APIs can change before general availability. It runs on Vercel or as a self-hosted Node server.

**Where it could help us.** The first candidate to evaluate for the Phase 5 specialist, behind the PAA task and tool boundary, covering instructions, tools, skills, approvals, schedules and channels. It does not replace BrainDrive's main loop: Your Agent stays the manager. The spike validates it. Specialist model calls can go through AI SDK adapters. Building blocks 1, 2, 3, 5, 6, 7, 11, 17, 19. [repo](https://github.com/vercel/eve)

**License.** Apache 2.0 ([repo](https://github.com/vercel/eve)).

**Who's behind it.** Vercel ("Made by Vercel" on the repo), which earns from its hosting platform rather than from the code. Dave W notes Vercel has funded open source this way before, in the previous paradigm ([repo](https://github.com/vercel/eve)).

#### Vercel AI SDK (core tool and model primitives)

**What it is.** Vercel's TypeScript toolkit for model calls, tools and agents, including an MCP client.

**Where it could help us.** Per the 2026-11-08 guide, BrainDrive keeps its existing MCP and model support and extends adapters rather than adopting the AI SDK by default. A specialist (such as one built on Eve) may use it internally. Building blocks 1, 2, 19. [repo](https://github.com/vercel/ai)

**License.** Apache 2.0 (LICENSE file in the [repo](https://github.com/vercel/ai), read 2026-11-09).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/ai)).

#### PydanticAI

**What it is.** A Python-only agent framework. It ships almost daily, and V2 came nine months after V1.

**Where it could help us.** An alternative to Eve (the first specialist candidate to validate). The ChatGPT review ranked PydanticAI first, and it passed 27 of 29 checks on Oct 10, the two failures being the shared permission defect. Building blocks 1, 2, 3, 5, 6, 7, 9, 18. [repo](https://github.com/pydantic/pydantic-ai)

**License.** MIT ([repo](https://github.com/pydantic/pydantic-ai)).

**Who's behind it.** Pydantic, a small venture-backed company (about $17.2M raised, Sequoia led both rounds, per the). It earns money from Logfire, a hosted observability product, not from the code, so it needs PydanticAI popular and easy to run; Logfire sends nothing unless installed. The risks are one small company and release churn (Harness is still 0.x).

#### Strands Agents (AWS)

**What it is.** An agent framework with Python and TypeScript SDKs. The Harness is a separate 0.x product. The main repo is now named `strands-agents/harness-sdk`.

**Where it could help us.** The migration regression counterpart: run the same task on PydanticAI, then Strands, over the same owner folder. Building blocks 1, 2, 3, 5, 6, 7. [repo](https://github.com/strands-agents/harness-sdk)

**License.** Apache 2.0 ([repo](https://github.com/strands-agents/harness-sdk)).

**Who's behind it.** Amazon Web Services ([site](https://strandsagents.com)).

#### fx / libfx (Vercel Labs)

**What it is.** A small embeddable coding agent from Vercel Labs, with a Zig CLI and libfx for JS/Wasm. It loads skills and MCP. It is v0.0.16 and the repo marks it "Experimental. Use at your own risk."

**Where it could help us.** A light coding harness BrainDrive could embed for BrainDrive Code. Building blocks 1, 2, 3, 16. [repo](https://github.com/vercel-labs/fx)

**License.** Apache 2.0 ([repo](https://github.com/vercel-labs/fx)).

**Who's behind it.** Vercel Labs ([repo](https://github.com/vercel-labs/fx)).

#### Mastra

**What it is.** A TypeScript agent and workflow framework that runs as an ordinary Node application (per Codex review 2026-11-07).

**Where it could help us.** An adapter candidate beside Eve and PydanticAI behind the Agent Loop. Building block 1. [repo](https://github.com/mastra-ai/mastra)

**License.** Apache-2.0 core; enterprise directories use a separate license ([repo](https://github.com/mastra-ai/mastra), per Codex review 2026-11-07).

**Who's behind it.** Mastra's maintainers. A Codex review also names Kepler, but its role is not confirmed here ([repo](https://github.com/mastra-ai/mastra)).

### Durable tasks (Phase 5)

#### Vercel Workflow SDK

**What it is.** Vercel's durable function library for TypeScript. Eve is built on it. It self-hosts through the official Postgres world, `@workflow/world-postgres`, described as a production-ready self-hosted backend for Docker, Kubernetes and VMs ([docs](https://workflow-sdk.dev/worlds/postgres), per Codex review 2026-11-07).

**Where it could help us.** Durable waits, retries and resume. Building blocks 7, 10. [repo](https://github.com/vercel/workflow)

**License.** Apache 2.0 ([repo](https://github.com/vercel/workflow)).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/workflow)).

#### durable-harness (Vercel Labs)

**What it is.** A Vercel Labs harness that logs every model and tool step so a hosted agent can resume. Claude Code and Codex always run in Vercel Sandbox.

**Where it could help us.** Resume after a crash for hosted agents. Building block 7. [repo](https://github.com/vercel-labs/durable-harness)

**License.** Apache 2.0 ([repo](https://github.com/vercel-labs/durable-harness)).

**Who's behind it.** Vercel Labs ([repo](https://github.com/vercel-labs/durable-harness)).

#### MCP Tasks extension

**What it is.** A stable 2026-07-28 MCP extension for durable task handles, progress, cancellation and later result retrieval (per Codex review 2026-11-07). Per the 2026-11-08 guide it is a task handle protocol, not a durable execution engine.

**Where it could help us.** Long jobs that outlive one call while Your Agent stays the only caller, with no peer agent calls. Capability negotiation and persistent task storage still need our own work. Building blocks 7, 11. [spec](https://tasks.extensions.modelcontextprotocol.io/)

**License.** MCP and Agentic AI Foundation specification licensing (not independently verified) ([spec](https://tasks.extensions.modelcontextprotocol.io/)).

**Who's behind it.** The MCP project ([spec](https://tasks.extensions.modelcontextprotocol.io/)).

#### Temporal

**What it is.** A durable workflow engine. Temporal Schedules is its scheduling feature.

**Where it could help us.** Lets long tasks and schedules survive crashes. Building blocks 7, 10. rows 6 and 10

**License.** The server is MIT; cloud terms are separate ([repo](https://github.com/temporalio/temporal)).

**Who's behind it.** Temporal Technologies, a startup by the creators of Cadence ([repo](https://github.com/temporalio/temporal)).

#### DBOS and Restate

**What it is.** Two durable runtimes. DBOS is a Postgres-backed Python library. Restate is a server for resilient applications.

**Where it could help us.** Durable steps and schedules without Temporal. Building blocks 7, 10.

**License.** DBOS Python library is MIT ([repo](https://github.com/dbos-inc/dbos-transact-py)). Restate's server is BSL 1.1 with an extra use grant that bars using it for a public Restate platform service, meaning a managed service where third parties register and run their own deployments ([license](https://github.com/restatedev/restate/blob/main/LICENSE)). Restate needs a license review for BrainDrive's hosting design before any use.

**Who's behind it.** DBOS: DBOS, Inc. Restate: Restate Software, Inc. and Restate GmbH, who hold the license ([DBOS](https://github.com/dbos-inc), [Restate](https://github.com/restatedev/restate)).

### Logging and tests (Phase 5)

#### OpenTelemetry

**What it is.** The shared trace format. Both PydanticAI and Strands emit it, and GenAI conventions now live in a separate official repo.

**Where it could help us.** Execution evidence for owners. Phase 2 use: its GenAI and MCP conventions give field names for the activity record, such as the `execute_tool` span (`gen_ai.tool.name`, `gen_ai.tool.call.id`, `error.type`) and spans named like `tools/call <tool>`. They are still marked Development, so names may change; pin them in one file. Tool arguments and results are opt-in because they may hold sensitive information, so leave them out by default. Building block 8. [spec repo](https://github.com/open-telemetry/opentelemetry-specification)

**License.** The spec and the semantic conventions repos are Apache 2.0 ([spec](https://github.com/open-telemetry/opentelemetry-specification), [conventions](https://github.com/open-telemetry/semantic-conventions)).

**Who's behind it.** A community open-source project. It became a CNCF graduated project in May 2026 ([CNCF](https://www.cncf.io/projects/opentelemetry/), per Codex review 2026-11-07).

#### Pydantic Evals

**What it is.** A Python test and grading library, separate from the PydanticAI core.

**Where it could help us.** Repeatable behavior tests across framework adapters. Building block 9. [repo folder](https://github.com/pydantic/pydantic-ai/tree/main/pydantic_evals)

**License.** MIT, as part of the pydantic-ai repo ([repo](https://github.com/pydantic/pydantic-ai)).

**Who's behind it.** Pydantic, the company behind PydanticAI (see above).

#### Inspect AI

**What it is.** A local evaluation framework with agent and tool evaluation, external coding-agent support, sandboxes, scorers and 200+ reusable evals (per Codex review 2026-11-07).

**Where it could help us.** Repeatable evaluation of agents and tools, alongside Pydantic Evals. Building block 9. [site](https://inspect.aisi.org.uk/)

**License.** MIT ([site](https://inspect.aisi.org.uk/), per Codex review 2026-11-07).

**Who's behind it.** The UK AI Security Institute and Meridian Labs ([site](https://inspect.aisi.org.uk/), per Codex review 2026-11-07).

### Scheduling and events (Phase 6)

#### iCalendar recurrence (RFC 5545)

**What it is.** The standard way to write repeat rules and time zones. It is a Proposed Standard from September 2009, updated by later RFCs.

**Where it could help us.** A portable schedule definition. Not an engine. Building block 10.

**License.** Not confirmed for this RFC. IETF RFCs fall under the IETF Trust's legal provisions ([RFC page](https://www.rfc-editor.org/info/rfc5545)).

**Who's behind it.** The IETF (Network Working Group, Standards Track) ([RFC page](https://www.rfc-editor.org/info/rfc5545)).

#### CloudEvents

**What it is.** A standard shape for event messages.

**Where it could help us.** A common form for triggers. Building blocks 10, 11. [repo](https://github.com/cloudevents/spec)

**License.** Apache 2.0 ([repo](https://github.com/cloudevents/spec)).

**Who's behind it.** The Cloud Native Computing Foundation (CNCF) ([repo](https://github.com/cloudevents/spec)).

#### AsyncAPI v3.1

**What it is.** A spec for describing event-driven APIs.

**Where it could help us.** Documents the events a schedule or trigger uses. Building blocks 10, 11. [repo](https://github.com/asyncapi/spec)

**License.** Apache 2.0 ([repo](https://github.com/asyncapi/spec)).

**Who's behind it.** The AsyncAPI Initiative, under the Linux Foundation, with a Technical Steering Committee ([site](https://www.asyncapi.com/about)).

#### Vercel Schedules (public beta)

**What it is.** A managed Vercel service for one-time and recurring schedules, announced in public beta on 2026-11-04. Public beta pricing is $5 per million runs and $10 per million creations on Pro and Enterprise; Hobby includes 500 creations and 5,000 runs ([changelog](https://vercel.com/changelog/vercel-schedules-is-now-in-public-beta), per Codex review 2026-11-07). Self-hosting and GA date are not stated.

**Where it could help us.** Eve agents hosted on Vercel can create schedules at run time. For owner-hosted BrainDrive it would sit behind an adapter. Building block 10. [blog](https://vercel.com/blog/introducing-vercel-schedules)

**License.** Proprietary service. SDK license not stated.

**Who's behind it.** Vercel ([blog](https://vercel.com/blog/introducing-vercel-schedules)).

### Coding agents (Phase 7)

#### Claude Agent SDK

**What it is.** Anthropic's SDK for building agents on Claude. Maturity is not stated in the pack.

**Where it could help us.** A way to build BrainDrive Code on a proven coding agent. Building blocks 1, 2, 3, 16.

**License.** The repo's license file is MIT, but its README says use is governed by Anthropic's Commercial Terms of Service, including for products you offer to your own customers ([repo](https://github.com/anthropics/claude-agent-sdk-python)).

**Who's behind it.** Anthropic ([repo](https://github.com/anthropics/claude-agent-sdk-python)).

#### Claude Code (wrapping)

**What it is.** Anthropic's coding agent. A prior Library experiment (archived 2026-09-24) found a custom harness slower and less accurate than working directly in Claude Code.

**Where it could help us.** An option for the owner's own coding agent with the builder kit; wrapping it in the managed builder waits on Anthropic's terms. Building blocks 1, 3.

**License.** Proprietary: all rights reserved, use subject to Anthropic's Commercial Terms of Service ([repo](https://github.com/anthropics/claude-code)). Wrapping may bar reselling usage. Not confirmed.

**Who's behind it.** Anthropic ([repo](https://github.com/anthropics/claude-code)).

#### OpenCode

**What it is.** A coding agent (202k stars) with an `opencode serve` HTTP API and a TypeScript SDK. Headless permission prompts hang unless run with `--auto`.

**Where it could help us.** The best open fit for an HTTP coding hand, and the managed builder's engine. No sandbox of its own. Building blocks 1, 2, 3. [repo](https://github.com/anomalyco/opencode)

**License.** MIT ([site](https://opencode.ai)). Resale terms not checked.

**Who's behind it.** Anomaly ("Built in the open by Anomaly"). It sells OpenCode Go, a monthly plan from $10, and a Console for model inference ([site](https://opencode.ai)).

#### OpenHands

**What it is.** A coding agent platform (85k stars) with a Python server and a built-in Docker sandbox.

**Where it could help us.** Best open option with a sandbox included, and the managed builder's fallback engine. Building blocks 1, 3. [repo](https://github.com/OpenHands/OpenHands)

**License.** MIT ([repo](https://github.com/OpenHands/OpenHands)).

**Who's behind it.** Not confirmed. The site and repo name an OpenHands organization but no company. It offers OpenHands Cloud and Enterprise options ([site](https://openhands.dev)).

#### Open Agents (Vercel)

**What it is.** A Vercel reference app, meant to be forked, for background coding agents.

**Where it could help us.** Shows how to keep the control plane apart from the sandbox. Building blocks 1, 3, 11. [repo](https://github.com/vercel-labs/open-agents)

**License.** MIT ([repo](https://github.com/vercel-labs/open-agents)).

**Who's behind it.** Vercel Labs ([repo](https://github.com/vercel-labs/open-agents)).

#### AI SDK 7 HarnessAgent (Vercel)

**What it is.** An open-source AI SDK 7 primitive that normalizes Codex, Claude Code and Pi harnesses behind one interface (per Codex review 2026-11-07).

**Where it could help us.** Consumed behind BrainDrive's agent adapter for the managed builder. Building blocks 1, 2. [AI SDK 7](https://vercel.com/changelog/ai-sdk-7)

**License.** Open source; exact license not checked ([AI SDK 7](https://vercel.com/changelog/ai-sdk-7)).

**Who's behind it.** Vercel ([AI SDK 7](https://vercel.com/changelog/ai-sdk-7)).

#### Agent Eval (Vercel Labs)

**What it is.** A separate evaluation framework for coding agents with Docker or Vercel Sandbox, repeat runs and separate verifiers (per Codex review 2026-11-07).

**Where it could help us.** Self-hosted evaluation of BrainDrive Code via Docker. Building block 9. [repo](https://github.com/vercel-labs/agent-eval)

**License.** MIT ([repo](https://github.com/vercel-labs/agent-eval), per Codex review 2026-11-07).

**Who's behind it.** Vercel Labs ([repo](https://github.com/vercel-labs/agent-eval)).

#### agent-browser and agent-desktop (Vercel Labs)

**What it is.** Two open-source tools for browser and accessibility-tree computer use (per Codex review 2026-11-07).

**Where it could help us.** Desktop and self-host computer use, behind BrainDrive permissions, sandboxing and redaction. Building block 3. [agent-browser](https://github.com/vercel-labs/agent-browser), [agent-desktop](https://github.com/vercel-labs/agent-desktop)

**License.** Apache-2.0 ([agent-browser](https://github.com/vercel-labs/agent-browser), [agent-desktop](https://github.com/vercel-labs/agent-desktop), per Codex review 2026-11-07).

**Who's behind it.** Vercel Labs ([agent-browser](https://github.com/vercel-labs/agent-browser)).

## 3. Only if a specific need comes up

Worth knowing about, but used only for a particular case: working with a big platform, complex branching, teams of agents, or agents on other systems.

### Vercel MCP

**What it is.** Vercel's official MCP server, hosted by Vercel at `https://mcp.vercel.com` (remote, Streamable HTTP). It manages Vercel projects, deployments, domains and DNS, environment variables, logs, analytics and Sandboxes, and can deploy code. Sign-in is OAuth, and the AI gets the same access as the owner's Vercel account; the owner approves each connection. Clients connect either after Vercel reviews them or, with no review, by identifying themselves with a Client ID Metadata Document (CIMD). It shows deployments as an interactive card, possibly an MCP App (not confirmed) ([docs](https://vercel.com/docs/agent-resources/vercel-mcp), checked 2026-11-09).

**Where it could help us.** A login-needing app from elsewhere, so Phase 3: the route for publishing the website to Vercel, with the Vercel login held by the local broker, not the app. A named test case in the Phase 2 top-50 app spike: it accepts a new sign-in client through CIMD, so BrainDrive should support CIMD as a client, and its deployment card is a real app from elsewhere with a screen. Its Sandboxes tools run code on Vercel's cloud, not the owner's machine, so they are not the Phase 2 sandbox. Building blocks 4 and 17.

**License.** Not stated; open-source status unknown. Use is under Vercel's AI Product Terms.

**Who's behind it.** Vercel.

### Microsoft Agent Framework

**What it is.** Microsoft's agent framework for Python and.NET. Its Python self-hosting packages are prerelease.

**Where it could help us.** A fit if BrainDrive hits a.NET or Microsoft integration need. Building blocks 1, 7, 11, 17. [repo](https://github.com/microsoft/agent-framework)

**License.** MIT ([repo](https://github.com/microsoft/agent-framework)).

**Who's behind it.** Microsoft ([repo](https://github.com/microsoft/agent-framework)).

### Google ADK

**What it is.** Google's Agent Development Kit. Its Skills support is experimental.

**Where it could help us.** A fit for a Google service need with a saved approval path. Building blocks 1, 5, 7, 16. [repo](https://github.com/google/adk-python)

**License.** Apache 2.0 ([repo](https://github.com/google/adk-python)).

**Who's behind it.** Google ([repo](https://github.com/google/adk-python)).

### LangGraph

**What it is.** A graph and checkpoint runtime from the LangChain family for building agents.

**Where it could help us.** First reserve, for durable branching or editable workflow state. Building blocks 1, 7. [repo](https://github.com/langchain-ai/langgraph)

**License.** The framework is MIT; the managed platform has separate terms ([repo](https://github.com/langchain-ai/langgraph)).

**Who's behind it.** LangChain, a company. Its repo points to LangSmith, its hosted product for debugging and deployment, which is how it earns money ([repo](https://github.com/langchain-ai/langgraph)).

### CrewAI

**What it is.** An open Python framework for role-based teams of agents. A commercial suite (AMP) adds a control plane and managed deployment.

**Where it could help us.** A fit for cooperating role-based teams. Building blocks 1, 11. [repo](https://github.com/crewAIInc/crewAI)

**License.** MIT ([repo](https://github.com/crewAIInc/crewAI)).

**Who's behind it.** CrewAI, a company. It earns money from AMP, the paid suite with managed deployment and enterprise support ([repo](https://github.com/crewAIInc/crewAI)).

### A2A (Agent2Agent)

**What it is.** An open protocol for agents on different systems to find and call each other.

**Where it could help us.** Optional way for agents to work with remote agents. Building block 11. rows 3 and 11, [repo](https://github.com/a2aproject/A2A)

**License.** Apache 2.0 ([repo](https://github.com/a2aproject/A2A)).

**Who's behind it.** The Linux Foundation, which Google donated it to ([repo](https://github.com/a2aproject/A2A)).

### OpenAI Agents API and SDK

**What it is.** OpenAI's agent SDK. No hosted managed-agent runtime was found as of the landscape. Its sandbox agents hand off to other providers (Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel), and a Temporal extension adds durability.

**Where it could help us.** A possible worker loop or sandbox route. Building blocks 1, 3, 7. [repo](https://github.com/openai/openai-agents-python)

**License.** The Python SDK is MIT ([repo](https://github.com/openai/openai-agents-python)). The hosted OpenAI API is a proprietary service.

**Who's behind it.** OpenAI ([repo](https://github.com/openai/openai-agents-python)).

### Omnara

**What it is.** An open-source agent control plane and self-hostable alternative to Claude Managed Agents. It has 4 core contributors and 2.8k stars, and pivoted on 2026-08-05, so it is young in this form.

**Where it could help us.** The self-host co-candidate with Eve, with a thin adapter close to the Claude Managed Agents API. Building blocks 1, 7, 13. [repo](https://github.com/omnara-ai/omnara)

**License.** Apache 2.0 ([repo](https://github.com/omnara-ai/omnara)).

**Who's behind it.** Omnara, a YC-backed startup (YC per the Library landscape; not on the repo page). It earns money from Omnara Cloud, with pay-as-you-go models and sandboxes, and offers managed setups in a customer's own cloud ([repo](https://github.com/omnara-ai/omnara)).

### Nostr

**What it is.** An open protocol where an owner's identity is a cryptographic key pair and messages are signed. Its optional specs (NIPs) include signed HTTP authentication (NIP-98) and signer interfaces (NIP-07, NIP-46).

**Where it could help us.** An optional owner-identity candidate behind PAA Auth. It is not mandatory. It does not replace OAuth, delegated grants or account recovery, and key rotation and lost-device recovery need their own design. Specialists never get the owner's private key. Building block 12. [NIP-98](https://github.com/nostr-protocol/nips/blob/master/98.md)

**License.** The NIPs are public domain ([NIPs README](https://github.com/nostr-protocol/nips), read 2026-11-09). Licenses of client and relay software vary and were not rechecked.

**Who's behind it.** No single company. An open community that keeps the NIPs repository on GitHub ([repo](https://github.com/nostr-protocol/nips)).

### Streamdown

**What it is.** Vercel's drop-in replacement for react-markdown, built for streaming AI output.

**Where it could help us.** A candidate renderer at the display layer, not mandatory (guide block 17). Chat markdown still loads nothing remote. Building block 17. [repo](https://github.com/vercel/streamdown)

**License.** Apache 2.0 (LICENSE file in the [repo](https://github.com/vercel/streamdown), read 2026-11-09).

**Who's behind it.** Vercel ([repo](https://github.com/vercel/streamdown)).

### Adaptive Cards

**What it is.** A Microsoft format for exchanging card content in a common way across hosts.

**Where it could help us.** A candidate at the card layer, not mandatory (guide block 17). Building block 17. [repo](https://github.com/microsoft/AdaptiveCards)

**License.** MIT ([repo](https://github.com/microsoft/AdaptiveCards), read 2026-11-09).

**Who's behind it.** Microsoft ([repo](https://github.com/microsoft/AdaptiveCards)).

### Kill Bill

**What it is.** Open subscription billing and payments platform, in production since 2010, with usage metering, invoicing, credits, tax and dunning.

**Where it could help us.** A mature open option; prepaid drawdown is not confirmed. Building block 14. [repo](https://github.com/killbill/killbill).

**License.** Apache 2.0.

**Who's behind it.** The Billing Project, LLC, funded by sponsors and its paid Aviate edition.

### Flexprice

**What it is.** Open-core usage, credit and hybrid pricing with real-time metering, wallets and credit grants.

**Where it could help us.** Similar to Lago, with the same AGPL hosting tradeoff. Building block 14. [repo](https://github.com/flexprice/flexprice).

**License.** AGPL-3.0, with a commercially licensed enterprise folder.

**Who's behind it.** Squirrelly Technologies Private Limited. Funding not confirmed.

### basic-memory

**What it is.** Local Markdown notes with YAML frontmatter and wikilinks, a SQLite index and tools to read, search, list, write, edit, move and delete. It has no local version history (cloud only). The version is around v0.23; the release date was not confirmed.

**Where it could help us.** A design reference for the Memory-tools server only. Its license is strong copyleft, so do not depend on it. Building block 2. [repo](https://github.com/basicmachines-co/basic-memory)

**License.** AGPL-3.0.

**Who's behind it.** Basic Machines ([repo](https://github.com/basicmachines-co/basic-memory)).

### IBM ContextForge

**What it is.** An open-source MCP gateway platform with JWT, basic and SSO sign-in, rate limits, role-based access and a log viewer. It is heavy. Tool-level filtering is not confirmed.

**Where it could help us.** A heavy option for the internet-facing Gateway, only if agentgateway and Docker MCP Gateway do not fit. Building blocks 12, 13. [repo](https://github.com/IBM/mcp-context-forge)

**License.** Apache-2.0.

**Who's behind it.** IBM ([repo](https://github.com/IBM/mcp-context-forge)).

### in-toto

**What it is.** A standard envelope for signed claims about how software was built. SLSA provenance uses it. The page says it is still under development.

**Where it could help us.** Defer until there is a public update channel or other publishers. See also [The Update Framework (TUF)](#the-update-framework-tuf). Building block 13. [repo](https://github.com/in-toto/attestation)

**License.** Not confirmed.

**Who's behind it.** A CNCF project ([repo](https://github.com/in-toto/attestation)).

### Machine Payments Protocol (MPP)

**What it is.** An open protocol that lets software pay for something inside the same web request: the server answers "payment required" with a price, the buyer pays and asks again, and the server returns the result with a receipt. It covers cards, stablecoins and Bitcoin Lightning, can run a tab for many small payments, and has a binding for MCP tool calls. It states it is compatible with x402. The core spec is an internet standards draft. Read from the project's own pages on 2026-11-11; fees, version and date are not stated there.

**Where it could help us.** A candidate, beside x402 and the agent-checkout protocols, for Your Agent paying an outside service per use, once spending limits and owner approval exist. Also one possible answer to how other creators are paid for apps. Not for Pro packages, where ordinary Stripe checkout is simpler. Building block 14. [overview](https://mpp.dev/overview), [draft spec](https://datatracker.ietf.org/doc/draft-httpauth-payment/)

**License.** Not confirmed.

**Who's behind it.** Stripe and Tempo wrote it together; the software kits are maintained by Tempo Labs and Wevm ([overview](https://mpp.dev/overview)).

## 4. Looked at and parked

Reviewed and set aside for now, kept as examples of what we looked at.

### OKF (Open Knowledge Format)

**What it is.** A knowledge format. The repo was created 2026-08-11 and had 6 commits, no tags and 49 open issues when spot-checked on 2026-10-31. Nothing outside Google reads it.

**Where it could help us.** Could carry Expert know-how and owner memory for download and import. Building blocks 5, 16.

**License.** Not confirmed. No official repo link was recorded in the pack, so it was not looked up.

**Who's behind it.** Google, per the 2026-10-31 spot-check. Not confirmed from an official page.

### Claude Managed Agents

**What it is.** Anthropic's hosted agent service. It has been in public beta since 2026-04, supports Claude models only, and is not ZDR-eligible.

**Where it could help us.** A ready hosted runtime with sandboxes, vaults and memory. Building blocks 1, 3, 13.

**License.** Proprietary service.

**Who's behind it.** Anthropic.

### Polar

**What it is.** A billing platform and merchant of record for AI products: it sells on your behalf and bills tokens, runs and credits.

**Where it could help us.** Parked: as merchant of record it would be the seller, which conflicts with BrainDrive selling directly.

**License.** Apache 2.0 repo; self-hosting not confirmed.

**Who's behind it.** Polar, which earns per-transaction fees ([fees](https://polar.sh/docs/documentation/polar-as-merchant-of-record/fees)).

### UniBee

**What it is.** Gateway-agnostic subscription billing with metering, invoicing and dunning.

**Where it could help us.** Parked: little activity since 2026-01-06.

**License.** AGPL-3.0.

**Who's behind it.** A small Tallinn-based team; funding not confirmed.

### Autumn

**What it is.** A billing and entitlement layer on top of Stripe for credits, usage limits and plans.

**Where it could help us.** Parked until its license can be confirmed.

**License.** Not confirmed; the docs say open source, but the server repo was not found.

**Who's behind it.** Not confirmed.

### Paddle and Lemon Squeezy

**What it is.** Merchants of record that collect tax and sell on your behalf.

**Where it could help us.** Parked for the same reason as Polar.

**License.** Proprietary.

**Who's behind it.** Paddle is independent; Lemon Squeezy shows a Stripe link that its page does not explain.

## At a glance

| Name | Tier | How we'd use it | Phases |
|---|---|---|---|
| [Agent Plugins 1.0](#agent-plugins-10) | 1. Starting with | Build from | 1, 2, 5 |
| [Agent Skills](#agent-skills) | 1. Starting with | Use as is | 1, 5 |
| [MCP (Model Context Protocol)](#mcp-model-context-protocol) | 1. Starting with | Use as is | 2, 5 |
| [MCP Apps](#mcp-apps) | 1. Starting with | Build from | 2, 3 |
| [MCP-UI](#mcp-ui) | 2. Leading candidate | Consider | 2 |
| [Open Agent Spec (Oracle)](#open-agent-spec-oracle) | 1. Starting with | Build from | 5 |
| [Docker (with OCI and sandbox providers)](#docker-with-oci-and-sandbox-providers) | 1. Starting with | Use as is (BrainDrive already runs in Docker); as the sandbox for other people's code, still to evaluate | 2, 4, 5, 7 |
| [OAuth for native apps (RFC 8252)](#oauth-for-native-apps-rfc-8252) | 1. Starting with | Use as is | 3 |
| [OAuth security best practice (RFC 9700)](#oauth-security-best-practice-rfc-9700) | 1. Starting with | Use as is | 3 |
| [Tailscale remote access](#tailscale-remote-access) | 1. Starting with | Use as is | 4 |
| [Stripe (payments, Billing, Meters and credit grants)](#stripe-payments-billing-meters-and-credit-grants) | 1. Starting with | Use as is (payments); Consider (billing) | 2, 3, 5 |
| [Claude plugin manifest](#claude-plugin-manifest) | 2. Leading candidate | Consider | 1 |
| [Eve](#eve) | 2. Leading candidate | Consider (behind the PAA Agent Loop if the spike confirms); first candidate to evaluate | 5, 7 |
| [Vercel AI SDK (core tool and model primitives)](#vercel-ai-sdk-core-tool-and-model-primitives) | 2. Leading candidate | Consider | 5 |
| [PydanticAI](#pydanticai) | 2. Leading candidate | Consider | 5 |
| [Strands Agents (AWS)](#strands-agents-aws) | 2. Leading candidate | Consider | 5 |
| [fx / libfx (Vercel Labs)](#fx--libfx-vercel-labs) | 2. Leading candidate | Consider | 7 |
| [Mastra](#mastra) | 2. Leading candidate | Consider | 5 |
| [SQLite](#sqlite) | 2. Leading candidate | Consider | 1, 5 |
| [Vercel Workflow SDK](#vercel-workflow-sdk) | 2. Leading candidate | Consider | 5, 6 |
| [durable-harness (Vercel Labs)](#durable-harness-vercel-labs) | 2. Leading candidate | Consider | 5 |
| [MCP Tasks extension](#mcp-tasks-extension) | 2. Leading candidate | Consider | 5 |
| [Temporal](#temporal) | 2. Leading candidate | Consider | 5, 6 |
| [DBOS and Restate](#dbos-and-restate) | 2. Leading candidate | Consider | 6 |
| [Vercel Sandbox](#vercel-sandbox) | 2. Leading candidate | Consider | 2, 5 |
| [microsandbox](#microsandbox) | 2. Leading candidate | Consider | 2, 5 |
| [OpenTelemetry](#opentelemetry) | 2. Leading candidate | Consider | 5 |
| [Pydantic Evals](#pydantic-evals) | 2. Leading candidate | Consider | 5 |
| [Inspect AI](#inspect-ai) | 2. Leading candidate | Consider | 5 |
| [Metronome (Stripe usage-based billing)](#metronome-stripe-usage-based-billing) | 2. Leading candidate | Consider | 5 |
| [OpenMeter](#openmeter) | 2. Leading candidate | Consider | 5 |
| [Lago](#lago) | 2. Leading candidate | Consider | 5 |
| [Vercel AI Gateway](#vercel-ai-gateway) | 2. Leading candidate | Consider | 2 |
| [AG-UI](#ag-ui) | 2. Leading candidate | Consider | 2, 4 |
| [A2UI (Google)](#a2ui-google) | 2. Leading candidate | Consider (optional, bundled inside an MCP App; not a substitute) | 2 |
| [json-render (Vercel Labs)](#json-render-vercel-labs) | 2. Leading candidate | Consider (optional, bundled inside an MCP App; not a substitute) | 2 |
| [AI SDK UI (Vercel)](#ai-sdk-ui-vercel) | 2. Leading candidate | Consider | 2 |
| [Chat SDK (Vercel)](#chat-sdk-vercel) | 2. Leading candidate | Consider | 2 |
| [MCP Registry and tool listing standards](#mcp-registry-and-tool-listing-standards) | 2. Leading candidate | Consider | 2, 3 |
| [MCP SDKs (TypeScript and Python)](#mcp-sdks-typescript-and-python) | 2. Leading candidate | Consider | 2 |
| [MCP reference servers (Filesystem and Git)](#mcp-reference-servers-filesystem-and-git) | 2. Leading candidate | Consider | 2 |
| [agentgateway](#agentgateway) | 2. Leading candidate | Consider | 2 |
| [Docker MCP Gateway](#docker-mcp-gateway) | 2. Leading candidate | Consider | 2 |
| [Cloudflare Tunnel](#cloudflare-tunnel) | 2. Leading candidate | Consider | 2 |
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](#token-revocation-rfc-7009-and-dpop-rfc-9449) | 2. Leading candidate | Consider | 2 |
| [Sigstore cosign](#sigstore-cosign) | 2. Leading candidate | Consider | 2 |
| [npm package provenance](#npm-package-provenance) | 2. Leading candidate | Consider | 2 |
| [SBOM formats (CycloneDX and SPDX)](#sbom-formats-cyclonedx-and-spdx) | 2. Leading candidate | Consider | 2 |
| [SLSA](#slsa) | 2. Leading candidate | Consider | 2 |
| [MCPB signing (.mcpb bundles)](#mcpb-signing-mcpb-bundles) | 2. Leading candidate | Consider | 2 |
| [MCP authorization](#mcp-authorization) | 2. Leading candidate | Consider | 3 |
| [Nango](#nango) | 2. Leading candidate | Consider | 3 |
| [Vercel Connect](#vercel-connect) | 2. Leading candidate | Consider | 3 |
| [AuthZEN, OPA, Cedar and OpenFGA](#authzen-opa-cedar-and-openfga) | 2. Leading candidate | Consider | 3 |
| [OIDC (OpenID Connect)](#oidc-openid-connect) | 2. Leading candidate | Consider | 4 |
| [OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)](#oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693) | 2. Leading candidate | Consider | 3 |
| [WebAuthn Level 3 (passkeys)](#webauthn-level-3-passkeys) | 2. Leading candidate | Consider | 3, 4 |
| [just-secrets (Vercel Labs)](#just-secrets-vercel-labs) | 2. Leading candidate | Consider | 3 |
| [1Password](#1password) | 2. Leading candidate | Consider | 3 |
| [The Update Framework (TUF)](#the-update-framework-tuf) | 2. Leading candidate | Consider | 4, 5 |
| [iCalendar recurrence (RFC 5545)](#icalendar-recurrence-rfc-5545) | 2. Leading candidate | Use as is (proposed) | 6 |
| [CloudEvents](#cloudevents) | 2. Leading candidate | Consider | 6 |
| [AsyncAPI v3.1](#asyncapi-v31) | 2. Leading candidate | Consider | 6 |
| [Vercel Schedules (public beta)](#vercel-schedules-public-beta) | 2. Leading candidate | Consider | 6 |
| [Claude Agent SDK](#claude-agent-sdk) | 2. Leading candidate | Consider | 7 |
| [Claude Code (wrapping)](#claude-code-wrapping) | 2. Leading candidate | Consider | 7 |
| [OpenCode](#opencode) | 2. Leading candidate | Build from | 7 |
| [OpenHands](#openhands) | 2. Leading candidate | Consider | 7 |
| [Open Agents (Vercel)](#open-agents-vercel) | 2. Leading candidate | Consider | 2, 7 |
| [AI SDK 7 HarnessAgent (Vercel)](#ai-sdk-7-harnessagent-vercel) | 2. Leading candidate | Consider | 7 |
| [Agent Eval (Vercel Labs)](#agent-eval-vercel-labs) | 2. Leading candidate | Consider | 7 |
| [agent-browser and agent-desktop (Vercel Labs)](#agent-browser-and-agent-desktop-vercel-labs) | 2. Leading candidate | Consider | 7 |
| [Vercel MCP](#vercel-mcp) | 3. If needed | Consider | 2 (spike), 3 |
| [Microsoft Agent Framework](#microsoft-agent-framework) | 3. If needed | Consider | 5 |
| [Google ADK](#google-adk) | 3. If needed | Consider | 5 |
| [LangGraph](#langgraph) | 3. If needed | Consider | 5 |
| [CrewAI](#crewai) | 3. If needed | Consider | 5 |
| [A2A (Agent2Agent)](#a2a-agent2agent) | 3. If needed | Consider | 5 |
| [OpenAI Agents API and SDK](#openai-agents-api-and-sdk) | 3. If needed | Consider | 5 |
| [Omnara](#omnara) | 3. If needed | Consider | 5 |
| [Nostr](#nostr) | 3. If needed | Consider | 3 |
| [Streamdown](#streamdown) | 3. If needed | Consider | 2 |
| [Adaptive Cards](#adaptive-cards) | 3. If needed | Consider | 2 |
| [Kill Bill](#kill-bill) | 3. If needed | Consider | 5 |
| [Flexprice](#flexprice) | 3. If needed | Consider | 5 |
| [basic-memory](#basic-memory) | 3. If needed | Consider | 2 |
| [IBM ContextForge](#ibm-contextforge) | 3. If needed | Consider | 2 |
| [in-toto](#in-toto) | 3. If needed | Consider | 2 |
| [Machine Payments Protocol (MPP)](#machine-payments-protocol-mpp) | 3. If needed | Consider | 3, 5 |
| [OKF (Open Knowledge Format)](#okf-open-knowledge-format) | 4. Parked | Set aside | 1 |
| [Claude Managed Agents](#claude-managed-agents) | 4. Parked | Set aside | 5 |
| [Polar](#polar) | 4. Parked | Set aside | 5 |
| [UniBee](#unibee) | 4. Parked | Set aside | 5 |
| [Autumn](#autumn) | 4. Parked | Set aside | 5 |
| [Paddle and Lemon Squeezy](#paddle-and-lemon-squeezy) | 4. Parked | Set aside | 5 |

## Sources

| Document | Date | Status |
|---|---|---|
| | 2026-11-10 | Research note, partly unverified |
| | 2026-11-10 | Research note, partly unverified |
| | 2026-11-06 | Research note (Q80) |
| Official project sites, repos and standards pages (linked in each entry) | read 2026-11-06 to 2026-11-09 | Primary sources |
| | 2026-11-06 | Research, partly unverified |
| | 2026-11-06 | Research (vendor page) |
| | 2026-11-03 | Research, documentation only |
| | Undated (file 2026-11-06) | Research, author's assessment |
| | 2026-10-10 | Executed |
| | 2026-10-10 and 2026-10-12 | Executed |
| | 2026-10-26 | Research, no tests run |
| | 2026-09 (Omnara checked 2026-09-02) | Research |
| | 2026-10-08 and 2026-10-09 | Executed trial |
| | 2026-09-30 | Executed, synthetic |
| | 2026-10-31 | Research, parked |
