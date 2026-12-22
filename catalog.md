# Full research catalog · 101 entries

[Open directory](directory.md) · [Browse by problem](README.md#browse-by-problem) · [Review queue](review.md)

We prioritize open standards and software that let owners switch providers and keep their data. We research proprietary alternatives to understand dependencies and gaps in open options. Inclusion does not imply endorsement.

[Open standards and protocols (31)](#open-standards-and-protocols) · [Emerging open specifications (4)](#emerging-open-specifications) · [Open-source implementations (45)](#open-source-implementations) · [Commercial and proprietary alternatives (17)](#commercial-and-proprietary-alternatives) · [Pending classification (4)](#pending-classification)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [A2A (Agent2Agent)](technologies/a2a-agent2agent.md) | Apache-2.0 † | Linux Foundation | N/A | Can a second client discover and call the same agent? |
| [A2UI (Google)](technologies/a2ui-google.md) | Apache-2.0 † | A2UI project | N/A | Which components can both hosts render? |
| [Adaptive Cards](technologies/adaptive-cards.md) | MIT † | Microsoft | N/A | Which card actions depend on the host? |
| [AG-UI](technologies/ag-ui.md) | MIT † | CopilotKit | N/A | Can a different frontend replay the same events? |
| [Agent Plugins 1.0](technologies/agent-plugins-10.md) | CC BY 4.0 text, Apache-2.0 code † | Community steering committee | N/A | Which plugin features survive a host change? |
| [Agent Skills](technologies/agent-skills.md) | CC BY 4.0 docs, Apache-2.0 code † | LF Projects, lead maintainers | N/A | Can another agent run the skill and its scripts? |
| [AsyncAPI v3.1](technologies/asyncapi-v31.md) | Apache-2.0 † | AsyncAPI Initiative | N/A | Can another broker use the same bindings? |
| [AuthZEN, OPA, Cedar and OpenFGA](technologies/authzen-opa-cedar-and-openfga.md) | AuthZEN terms unknown, engines Apache-2.0 † | OpenID Foundation (AuthZEN) | Unknown | Can policy decisions survive an engine swap? |
| [CloudEvents](technologies/cloudevents.md) | Apache-2.0 † | CNCF | N/A | Does the receiver preserve event attributes? |
| [iCalendar recurrence (RFC 5545)](technologies/icalendar-recurrence-rfc-5545.md) | IETF terms, scope unchecked † | IETF | N/A | Will the schedule survive a time zone change? |
| [MCP (Model Context Protocol)](technologies/mcp.md) | Apache-2.0 and legacy MIT † | Agentic AI Foundation | N/A | Which tools work unchanged in another host? |
| [MCP Apps](technologies/mcp-apps.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Can another host render the same app safely? |
| [MCP authorization](technologies/mcp-authorization.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Can the owner reconnect through a new client? |
| [MCP Tasks extension](technologies/mcp-tasks-extension.md) | Check revision † | MCP project | N/A | Can another client resume tracking a task? |
| [MCPB signing (.mcpb bundles)](technologies/mcpb-signing-mcpb-bundles.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Will another host verify the bundle signature? |
| [Nostr](technologies/nostr.md) | Public domain (NIPs) † | Community | N/A | Can the owner move keys and switch relays? |
| [OAuth for native apps (RFC 8252)](technologies/oauth-for-native-apps-rfc-8252.md) | IETF terms † | IETF | N/A | Does the provider accept a replacement client? |
| [OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)](technologies/oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693.md) | IETF terms † | IETF | N/A | Does the next issuer preserve the requested scope? |
| [OAuth security best practice (RFC 9700)](technologies/oauth-security-best-practice-rfc-9700.md) | IETF terms † | IETF | N/A | Which safeguards require provider support? |
| [OIDC (OpenID Connect)](technologies/oidc-openid-connect.md) | Unknown | OpenID Foundation | N/A | How are accounts matched after an issuer change? |
| [Open Agent Spec (Oracle)](technologies/open-agent-spec-oracle.md) | Apache-2.0 † | Oracle | N/A | Can a second runtime execute the same agent? |
| [Open Badges 3.0](technologies/open-badges.md) | 1EdTech specification license | 1EdTech Consortium | N/A | Can a learner export a signed badge and have another app check the achievement and recipient? |
| [OpenTelemetry](technologies/opentelemetry.md) | Apache-2.0 (spec) † | CNCF | N/A | Can you switch collectors without losing traces? |
| [SBOM formats (CycloneDX and SPDX)](technologies/sbom-formats-cyclonedx-and-spdx.md) | CycloneDX Apache-2.0, SPDX unchecked † | OWASP and Ecma (CycloneDX) | N/A | Which fields survive format conversion? |
| [Selective Disclosure for JSON Web Tokens (SD-JWT)](technologies/sd-jwt.md) | IETF Trust provisions | IETF | N/A | Can another verifier check just the result and tell the learner which identifiers remain visible? |
| [SLSA](technologies/slsa.md) | Community Specification License 1.0 † | Linux Foundation | N/A | Can another builder produce equivalent evidence? |
| [SPIFFE, SPIRE and IETF WIMSE](technologies/spiffe-spire-and-ietf-wimse.md) | Apache-2.0 (SPIFFE and SPIRE), IETF Trust terms (WIMSE draft) | SPIFFE and SPIRE projects (CNCF), IETF WIMSE working group | Yes | Can a new issuer preserve SPIFFE IDs and trust bundles without changes to the apps? |
| [The Update Framework (TUF)](technologies/the-update-framework-tuf.md) | Community Specification License † | CNCF | N/A | Who controls the keys when the update host changes? |
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | IETF terms † | IETF | N/A | Can the owner revoke tokens after switching clients? |
| [W3C Verifiable Credentials Data Model 2.0](technologies/verifiable-credentials.md) | W3C permissive document license | W3C | N/A | Can a second app verify an exported credential after the first wallet closes? |
| [WebAuthn Level 3 (passkeys)](technologies/webauthn-level-3-passkeys.md) | W3C patent policy, license unchecked † | W3C | N/A | Can the owner sign in after switching devices? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [A2A (Agent2Agent)](technologies/a2a-agent2agent.md) | protocol | ai-communication | unknown | watching | Unknown |
| [A2UI (Google)](technologies/a2ui-google.md) | specification | interactive-apps | unknown | candidate | Unknown |
| [Adaptive Cards](technologies/adaptive-cards.md) | specification | interactive-apps | unknown | watching | Unknown |
| [AG-UI](technologies/ag-ui.md) | protocol | interactive-apps | unknown | candidate | Unknown |
| [Agent Plugins 1.0](technologies/agent-plugins-10.md) | specification | skills-plugins | unknown | unknown | Unknown |
| [Agent Skills](technologies/agent-skills.md) | specification | skills-plugins | unknown | unknown | Unknown |
| [AsyncAPI v3.1](technologies/asyncapi-v31.md) | specification | scheduling-workflows | unknown | candidate | Unknown |
| [AuthZEN, OPA, Cedar and OpenFGA](technologies/authzen-opa-cedar-and-openfga.md) | protocol, software | permissions-security | unknown | candidate | Unknown |
| [CloudEvents](technologies/cloudevents.md) | standard | scheduling-workflows | unknown | candidate | Unknown |
| [iCalendar recurrence (RFC 5545)](technologies/icalendar-recurrence-rfc-5545.md) | standard | scheduling-workflows | unknown | candidate | Unknown |
| [MCP (Model Context Protocol)](technologies/mcp.md) | protocol | tools-connections | unknown | unknown | Unknown |
| [MCP Apps](technologies/mcp-apps.md) | specification | interactive-apps | unknown | unknown | Unknown |
| [MCP authorization](technologies/mcp-authorization.md) | specification | tools-connections | unknown | candidate | Unknown |
| [MCP Tasks extension](technologies/mcp-tasks-extension.md) | specification | scheduling-workflows | unknown | candidate | Unknown |
| [MCPB signing (.mcpb bundles)](technologies/mcpb-signing-mcpb-bundles.md) | specification | skills-plugins | unknown | candidate | Unknown |
| [Nostr](technologies/nostr.md) | protocol | ai-communication | unknown | watching | Unknown |
| [OAuth for native apps (RFC 8252)](technologies/oauth-for-native-apps-rfc-8252.md) | standard | identity-authentication | unknown | unknown | Unknown |
| [OAuth Rich Authorization Requests (RFC 9396) and Token Exchange (RFC 8693)](technologies/oauth-rich-authorization-requests-rfc-9396-and-token-exchange-rfc-8693.md) | standard | identity-authentication | unknown | candidate | Unknown |
| [OAuth security best practice (RFC 9700)](technologies/oauth-security-best-practice-rfc-9700.md) | standard | identity-authentication | unknown | unknown | Unknown |
| [OIDC (OpenID Connect)](technologies/oidc-openid-connect.md) | standard | identity-authentication | unknown | candidate | Unknown |
| [Open Agent Spec (Oracle)](technologies/open-agent-spec-oracle.md) | specification | agent-frameworks | unknown | unknown | Unknown |
| [Open Badges 3.0](technologies/open-badges.md) | standard | portable-achievements | prototyped | watching | 2026-12-17 |
| [OpenTelemetry](technologies/opentelemetry.md) | standard | observability-evals | unknown | candidate | Unknown |
| [SBOM formats (CycloneDX and SPDX)](technologies/sbom-formats-cyclonedx-and-spdx.md) | specification | permissions-security | unknown | candidate | Unknown |
| [Selective Disclosure for JSON Web Tokens (SD-JWT)](technologies/sd-jwt.md) | standard | share-a-result | prototyped | watching | 2026-12-17 |
| [SLSA](technologies/slsa.md) | specification, framework | permissions-security | unknown | candidate | Unknown |
| [SPIFFE, SPIRE and IETF WIMSE](technologies/spiffe-spire-and-ietf-wimse.md) | standard, specification, software | agent-identity | researched | watching | 2026-12-22 |
| [The Update Framework (TUF)](technologies/the-update-framework-tuf.md) | tool | permissions-security | unknown | candidate | Unknown |
| [Token revocation (RFC 7009) and DPoP (RFC 9449)](technologies/token-revocation-rfc-7009-and-dpop-rfc-9449.md) | standard | identity-authentication | unknown | candidate | Unknown |
| [W3C Verifiable Credentials Data Model 2.0](technologies/verifiable-credentials.md) | standard | portable-claims | compared | watching | 2026-12-17 |
| [WebAuthn Level 3 (passkeys)](technologies/webauthn-level-3-passkeys.md) | standard | identity-authentication | unknown | candidate | Unknown |

</details>

## Emerging open specifications

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [in-toto](technologies/in-toto.md) | Apache-2.0 (attestations) | CNCF | N/A | Can another verifier read the signed claim? |
| [Machine Payments Protocol (MPP)](technologies/machine-payments-protocol-mpp.md) | Unknown | Stripe and Tempo (authors) | N/A | Can another payment provider honor the same request? |
| [Thou (Block)](technologies/thou.md) | Apache-2.0 | Block | Yes | Will a second agent honor rejected memories and restrictions? |
| [Workload Authorization Grant (WAG)](technologies/workload-authorization-grant-wag.md) | IETF Trust provisions | Individual Internet-Draft authors | Partial | Will another service trust an identity provider the owner runs or chooses? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [in-toto](technologies/in-toto.md) | specification | permissions-security | unknown | watching | Unknown |
| [Machine Payments Protocol (MPP)](technologies/machine-payments-protocol-mpp.md) | protocol | ai-communication | unknown | watching | Unknown |
| [Thou (Block)](technologies/thou.md) | protocol | portable-personal-context | researched | watching | 2026-12-16 |
| [Thou (Block)](technologies/thou.md) | protocol | standing-restrictions | researched | watching | 2026-12-16 |
| [Workload Authorization Grant (WAG)](technologies/workload-authorization-grant-wag.md) | specification, protocol | agent-identity | researched | candidate | 2026-12-22 |
| [Workload Authorization Grant (WAG)](technologies/workload-authorization-grant-wag.md) | specification, protocol | permissions-security | researched | watching | 2026-12-22 |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Agent Eval (Vercel Labs)](technologies/agent-eval-vercel-labs.md) | MIT † | Vercel Labs | Yes | Can the evaluations run on local Docker? |
| [agent-browser and agent-desktop (Vercel Labs)](technologies/agent-browser-and-agent-desktop-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Which actions depend on a particular desktop? |
| [agentgateway](technologies/agentgateway.md) | Apache-2.0 † | Linux Foundation | Unknown | Can a replacement gateway enforce the same policies? |
| [AI SDK 7 HarnessAgent (Vercel)](technologies/ai-sdk-7-harnessagent-vercel.md) | Open source, terms unchecked † | Vercel | Unknown | What state survives a change of harness? |
| [AI SDK UI (Vercel)](technologies/ai-sdk-ui-vercel.md) | Apache-2.0 † | Vercel | Unknown | Can the UI consume another backend’s stream? |
| [basic-memory](technologies/basic-memory.md) | AGPL-3.0 † | Basic Machines | Yes | Can you rebuild the index from local Markdown? |
| [Chat SDK (Vercel)](technologies/chat-sdk-vercel.md) | MIT † | Vercel | Unknown | Which actions depend on the chat platform? |
| [CrewAI](technologies/crewai.md) | MIT framework † | CrewAI | Unknown | Which features require the managed suite? |
| [Docker (with OCI and sandbox providers)](technologies/docker.md) | Moby Apache-2.0, Desktop separate † | Docker (Moby) | Unknown | Can another runtime run the same OCI image? |
| [Docker MCP Gateway](technologies/docker-mcp-gateway.md) | MIT † | Docker | Unknown | Can server profiles move to another gateway? |
| [durable-harness (Vercel Labs)](technologies/durable-harness-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Can another host replay the execution log? |
| [Eve](technologies/eve.md) | Apache-2.0 † | Vercel | Unknown | Which runtime services must you replace? |
| [Flexprice](technologies/flexprice.md) | AGPL-3.0 core, enterprise separate † | Squirrelly Technologies | Unknown | Which billing functions require enterprise code? |
| [fx / libfx (Vercel Labs)](technologies/fx-libfx-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Can you reuse tools outside the embedded agent? |
| [Google ADK](technologies/google-adk.md) | Apache-2.0 † | Google | Unknown | Will the same skills load in another framework? |
| [IBM ContextForge](technologies/ibm-contextforge.md) | Apache-2.0 † | IBM | Unknown | Can you export gateway rules and tool registrations? |
| [Inspect AI](technologies/inspect-ai.md) | MIT † | UK AI Security Institute and Meridian Labs | Yes | Can another sandbox run the evaluation? |
| [json-render (Vercel Labs)](technologies/json-render-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Which components must another host implement? |
| [just-secrets (Vercel Labs)](technologies/just-secrets-vercel-labs.md) | MIT † | Vercel Labs | Unknown | What must be reconnected on a new device? |
| [Kill Bill](technologies/kill-bill.md) | Apache-2.0 † | The Billing Project | Unknown | Can you migrate subscriptions to another processor? |
| [Lago](technologies/lago.md) | AGPL-3.0 platform, MIT SDKs † | Lago | Unknown | Can another system reproduce invoices from usage data? |
| [LangGraph](technologies/langgraph.md) | MIT framework, hosted terms separate † | LangChain | Unknown | Can another runtime read the checkpoints? |
| [Mastra](technologies/mastra.md) | Apache-2.0 core, enterprise separate † | Mastra maintainers | Yes | Which workflows depend on enterprise features? |
| [MCP reference servers (Filesystem and Git)](technologies/mcp-reference-servers-filesystem-and-git.md) | Apache-2.0 and legacy MIT † | MCP steering group | Unknown | Can you preserve file access limits on a new host? |
| [MCP Registry and tool listing standards](technologies/mcp-registry-and-tool-listing-standards.md) | Registry Apache-2.0 and legacy MIT † | MCP project | Unknown | Can another registry serve the same listings? |
| [MCP SDKs (TypeScript and Python)](technologies/mcp-sdks-typescript-and-python.md) | TypeScript Apache-2.0 and MIT, Python MIT | MCP project | Unknown | Are tool schemas compatible across both SDKs? |
| [MCP-UI](technologies/mcp-ui.md) | Open source, terms unchecked † | Community | Unknown | Does the next host support the same UI resources? |
| [microsandbox](technologies/microsandbox.md) | Apache-2.0 runtime, cloud separate † | Super Rad Company | Yes | Does the new server support KVM? |
| [Microsoft Agent Framework](technologies/microsoft-agent-framework.md) | MIT † | Microsoft | Unknown | Can you run the agent outside its hosted environment? |
| [Omnara](technologies/omnara.md) | Apache-2.0 † | Omnara | Yes | Can the owner move the control plane to another server? |
| [Open Agents (Vercel)](technologies/open-agents-vercel.md) | MIT † | Vercel Labs | Unknown | What would replacing the sandbox require? |
| [OpenAI Agents API and SDK](technologies/openai-agents.md) | MIT Python SDK, API separate † | OpenAI | Unknown | Which features depend on hosted APIs? |
| [OpenCode](technologies/opencode.md) | MIT † | Anomaly | Unknown | Which tools and preferences move with the project? |
| [OpenHands](technologies/openhands.md) | MIT † | Unknown | Unknown | Can a second runtime reuse the workspace? |
| [OpenMeter](technologies/openmeter.md) | Apache-2.0 † | Unknown | Unknown | Can you export raw events and rebuild meter totals? |
| [Pydantic Evals](technologies/pydantic-evals.md) | MIT † | Pydantic | Unknown | Are test cases usable outside this framework? |
| [PydanticAI](technologies/pydanticai.md) | MIT † | Pydantic | Unknown | Can the same tool definitions work in another runtime? |
| [Sigstore cosign](technologies/sigstore-cosign.md) | Apache-2.0 | OpenSSF | Unknown | Can a new verifier check signatures offline? |
| [SQLite](technologies/sqlite.md) | Public domain † | SQLite and Hwaci | Yes | Can another application open the database file? |
| [Strands Agents (AWS)](technologies/strands.md) | Apache-2.0 † | AWS | Unknown | Which agent features depend on the harness? |
| [Streamdown](technologies/streamdown.md) | Apache-2.0 † | Vercel | Unknown | Will another renderer display the same Markdown? |
| [Temporal](technologies/temporal.md) | MIT server, cloud separate † | Temporal Technologies | Unknown | Can in-flight work move to a new server? |
| [UniBee](technologies/unibee.md) | AGPL-3.0 † | UniBee team | Unknown | Can customers switch payment gateways? |
| [Vercel AI SDK (core tool and model primitives)](technologies/vercel-ai-sdk-core-tool-and-model-primitives.md) | Apache-2.0 † | Vercel | Unknown | Which provider-specific options need translation? |
| [Vercel Workflow SDK](technologies/vercel-workflow-sdk.md) | Apache-2.0 † | Vercel | Yes | Can you resume workflows on a self-hosted backend? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Agent Eval (Vercel Labs)](technologies/agent-eval-vercel-labs.md) | tool | observability-evals | unknown | candidate | Unknown |
| [agent-browser and agent-desktop (Vercel Labs)](technologies/agent-browser-and-agent-desktop-vercel-labs.md) | tool | tools-connections | unknown | candidate | Unknown |
| [agentgateway](technologies/agentgateway.md) | tool | tools-connections | unknown | candidate | Unknown |
| [AI SDK 7 HarnessAgent (Vercel)](technologies/ai-sdk-7-harnessagent-vercel.md) | framework | agent-frameworks | unknown | candidate | Unknown |
| [AI SDK UI (Vercel)](technologies/ai-sdk-ui-vercel.md) | library | interactive-apps | unknown | candidate | Unknown |
| [basic-memory](technologies/basic-memory.md) | software | memory-storage | unknown | watching | Unknown |
| [Chat SDK (Vercel)](technologies/chat-sdk-vercel.md) | library | tools-connections | unknown | candidate | Unknown |
| [CrewAI](technologies/crewai.md) | framework | agent-frameworks | compared | watching | Unknown |
| [Docker (with OCI and sandbox providers)](technologies/docker.md) | runtime | deployment | unknown | in-use | Unknown |
| [Docker (with OCI and sandbox providers)](technologies/docker.md) | runtime | untrusted-code | unknown | candidate | Unknown |
| [Docker MCP Gateway](technologies/docker-mcp-gateway.md) | tool | tools-connections | unknown | candidate | Unknown |
| [durable-harness (Vercel Labs)](technologies/durable-harness-vercel-labs.md) | library | agent-frameworks | unknown | candidate | Unknown |
| [Eve](technologies/eve.md) | framework | agent-frameworks | compared | candidate | Unknown |
| [Flexprice](technologies/flexprice.md) | software | payments-commerce | compared | watching | Unknown |
| [fx / libfx (Vercel Labs)](technologies/fx-libfx-vercel-labs.md) | library | agent-frameworks | unknown | candidate | Unknown |
| [Google ADK](technologies/google-adk.md) | framework | agent-frameworks | compared | watching | Unknown |
| [IBM ContextForge](technologies/ibm-contextforge.md) | software | tools-connections | unknown | watching | Unknown |
| [Inspect AI](technologies/inspect-ai.md) | framework | observability-evals | unknown | candidate | Unknown |
| [json-render (Vercel Labs)](technologies/json-render-vercel-labs.md) | library | interactive-apps | unknown | candidate | Unknown |
| [just-secrets (Vercel Labs)](technologies/just-secrets-vercel-labs.md) | tool | identity-authentication | unknown | candidate | Unknown |
| [Kill Bill](technologies/kill-bill.md) | software | payments-commerce | compared | watching | Unknown |
| [Lago](technologies/lago.md) | software | payments-commerce | compared | candidate | Unknown |
| [LangGraph](technologies/langgraph.md) | framework, runtime | agent-frameworks | compared | watching | Unknown |
| [Mastra](technologies/mastra.md) | framework | agent-frameworks | unknown | candidate | Unknown |
| [MCP reference servers (Filesystem and Git)](technologies/mcp-reference-servers-filesystem-and-git.md) | tool | memory-storage | unknown | candidate | Unknown |
| [MCP Registry and tool listing standards](technologies/mcp-registry-and-tool-listing-standards.md) | software | discovery-distribution | unknown | candidate | Unknown |
| [MCP SDKs (TypeScript and Python)](technologies/mcp-sdks-typescript-and-python.md) | library | tools-connections | unknown | candidate | Unknown |
| [MCP-UI](technologies/mcp-ui.md) | library | interactive-apps | unknown | candidate | Unknown |
| [microsandbox](technologies/microsandbox.md) | runtime | sandboxes-execution | unknown | candidate | Unknown |
| [Microsoft Agent Framework](technologies/microsoft-agent-framework.md) | framework | agent-frameworks | compared | watching | Unknown |
| [Omnara](technologies/omnara.md) | commercial-service | hosting-deployment | unknown | watching | Unknown |
| [Open Agents (Vercel)](technologies/open-agents-vercel.md) | tool | agent-frameworks | unknown | candidate | Unknown |
| [OpenAI Agents API and SDK](technologies/openai-agents.md) | framework | agent-frameworks | compared | watching | Unknown |
| [OpenCode](technologies/opencode.md) | tool | agent-frameworks | unknown | candidate | Unknown |
| [OpenHands](technologies/openhands.md) | framework | agent-frameworks | unknown | candidate | Unknown |
| [OpenMeter](technologies/openmeter.md) | software | payments-commerce | compared | candidate | Unknown |
| [Pydantic Evals](technologies/pydantic-evals.md) | framework | observability-evals | unknown | candidate | Unknown |
| [PydanticAI](technologies/pydanticai.md) | framework | agent-frameworks | compared | candidate | Unknown |
| [Sigstore cosign](technologies/sigstore-cosign.md) | tool | permissions-security | unknown | candidate | Unknown |
| [SQLite](technologies/sqlite.md) | software | memory-storage | unknown | candidate | Unknown |
| [Strands Agents (AWS)](technologies/strands.md) | framework | agent-frameworks | compared | candidate | Unknown |
| [Streamdown](technologies/streamdown.md) | library | interactive-apps | unknown | watching | Unknown |
| [Temporal](technologies/temporal.md) | runtime | scheduling-workflows | unknown | candidate | Unknown |
| [UniBee](technologies/unibee.md) | software | payments-commerce | compared | set-aside | Unknown |
| [Vercel AI SDK (core tool and model primitives)](technologies/vercel-ai-sdk-core-tool-and-model-primitives.md) | library | models-inference | unknown | candidate | Unknown |
| [Vercel Workflow SDK](technologies/vercel-workflow-sdk.md) | library | scheduling-workflows | unknown | candidate | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [1Password](technologies/1password.md) | Proprietary service, MIT SDKs † | 1Password | Unknown | Can you move secrets and access rules to another vault? |
| [Claude Agent SDK](technologies/claude-agent-sdk.md) | MIT repo, commercial use terms † | Anthropic | Unknown | Which capabilities require the Claude service? |
| [Claude Code (wrapping)](technologies/claude-code-wrapping.md) | Proprietary † | Anthropic | Unknown | Can another coding agent take over the workspace? |
| [Claude Managed Agents](technologies/claude-managed-agents.md) | Proprietary service † | Anthropic | Unknown | Can you move sessions to another provider? |
| [Claude plugin manifest](technologies/claude-plugin-manifest.md) | Vendor format, terms unknown † | Anthropic | Unknown | Which manifest fields work in other hosts? |
| [Cloudflare Tunnel](technologies/cloudflare-tunnel.md) | Service terms unchecked † | Cloudflare | Unknown | Can you keep the same endpoints when changing tunnels? |
| [Metronome (Stripe usage-based billing)](technologies/metronome.md) | Proprietary service † | Stripe | Unknown | Can you move price schedules and prepaid balances? |
| [Nango](technologies/nango.md) | Elastic License 2.0 † | Nango | Partial | Which connections require the hosted service? |
| [Paddle and Lemon Squeezy](technologies/paddle-and-lemon-squeezy.md) | Proprietary services † | Paddle and Lemon Squeezy | Unknown | Who controls customer relationships after a move? |
| [Polar](technologies/polar.md) | Apache-2.0 repo, service separate † | Polar | Unknown | Can the seller migrate existing subscriptions? |
| [Stripe (payments, Billing, Meters and credit grants)](technologies/stripe.md) | Proprietary service, MIT SDKs † | Stripe | Unknown | What must customers reauthorize when moving? |
| [Tailscale remote access](technologies/tailscale-remote-access.md) | Proprietary service, BSD clients in part † | Tailscale | Unknown | Can you replace the coordination service? |
| [Vercel AI Gateway](technologies/vercel-ai-gateway.md) | Proprietary service † | Vercel | No | Can you retain model routing rules on another gateway? |
| [Vercel Connect](technologies/vercel-connect.md) | Proprietary service † | Vercel | Unknown | Which accounts need to be reconnected? |
| [Vercel MCP](technologies/vercel-mcp.md) | Vercel AI Product Terms † | Vercel | Unknown | Which tools require a Vercel account? |
| [Vercel Sandbox](technologies/vercel-sandbox.md) | Proprietary service, Apache-2.0 SDK † | Vercel | No | Can the same workload run on a different sandbox? |
| [Vercel Schedules (public beta)](technologies/vercel-schedules-public-beta.md) | Proprietary service † | Vercel | Unknown | Can you export schedules and retry settings? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [1Password](technologies/1password.md) | commercial-service | identity-authentication | unknown | candidate | Unknown |
| [Claude Agent SDK](technologies/claude-agent-sdk.md) | library | agent-frameworks | unknown | candidate | Unknown |
| [Claude Code (wrapping)](technologies/claude-code-wrapping.md) | tool | agent-frameworks | unknown | candidate | Unknown |
| [Claude Managed Agents](technologies/claude-managed-agents.md) | commercial-service | agent-frameworks | unknown | set-aside | Unknown |
| [Claude plugin manifest](technologies/claude-plugin-manifest.md) | specification | skills-plugins | unknown | candidate | Unknown |
| [Cloudflare Tunnel](technologies/cloudflare-tunnel.md) | commercial-service | hosting-deployment | unknown | candidate | Unknown |
| [Metronome (Stripe usage-based billing)](technologies/metronome.md) | commercial-service | payments-commerce | compared | candidate | Unknown |
| [Nango](technologies/nango.md) | commercial-service, software | tools-connections | unknown | candidate | Unknown |
| [Paddle and Lemon Squeezy](technologies/paddle-and-lemon-squeezy.md) | commercial-service | direct-selling | compared | set-aside | Unknown |
| [Polar](technologies/polar.md) | commercial-service, software | direct-selling | compared | set-aside | Unknown |
| [Stripe (payments, Billing, Meters and credit grants)](technologies/stripe.md) | commercial-service | payments | compared | in-use | Unknown |
| [Stripe (payments, Billing, Meters and credit grants)](technologies/stripe.md) | commercial-service | billing | compared | candidate | Unknown |
| [Tailscale remote access](technologies/tailscale-remote-access.md) | commercial-service | hosting-deployment | unknown | unknown | Unknown |
| [Vercel AI Gateway](technologies/vercel-ai-gateway.md) | commercial-service | models-inference | unknown | candidate | Unknown |
| [Vercel Connect](technologies/vercel-connect.md) | commercial-service | tools-connections | unknown | candidate | Unknown |
| [Vercel MCP](technologies/vercel-mcp.md) | software | tools-connections | unknown | watching | Unknown |
| [Vercel Sandbox](technologies/vercel-sandbox.md) | commercial-service | sandboxes-execution | unknown | candidate | Unknown |
| [Vercel Schedules (public beta)](technologies/vercel-schedules-public-beta.md) | commercial-service | scheduling-workflows | unknown | candidate | Unknown |

</details>

## Pending classification

Mixed or incomplete evidence. These entries stay outside the open directory until reviewed.

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Autumn](technologies/autumn.md) | Server license unknown † | Unknown | Unknown | Can you move entitlements away from Stripe? |
| [DBOS and Restate](technologies/dbos-and-restate.md) | DBOS Python MIT, Restate BSL 1.1 † | DBOS and Restate | Unknown | Which server uses require a separate license? |
| [npm package provenance](technologies/npm-package-provenance.md) | Unknown | Unknown | Unknown | Which registries can verify the same build? |
| [OKF (Open Knowledge Format)](technologies/okf-open-knowledge-format.md) | Unknown | Unknown | Unknown | Can a second independent reader import the files? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Autumn](technologies/autumn.md) | software | payments-commerce | compared | set-aside | Unknown |
| [DBOS and Restate](technologies/dbos-and-restate.md) | runtime | scheduling-workflows | unknown | candidate | Unknown |
| [npm package provenance](technologies/npm-package-provenance.md) | tool | permissions-security | unknown | candidate | Unknown |
| [OKF (Open Knowledge Format)](technologies/okf-open-knowledge-format.md) | specification | memory-storage | unknown | set-aside | Unknown |

</details>
