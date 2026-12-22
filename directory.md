# Open standards and software directory

[Full research catalog](catalog.md) · [Browse by problem](README.md#browse-by-problem)

Start with a format you can implement or code you can run. The full catalog also covers commercial services and records awaiting classification.

[Open standards and protocols (31)](#open-standards-and-protocols) · [Emerging open specifications (4)](#emerging-open-specifications) · [Open-source implementations (45)](#open-source-implementations)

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

## Emerging open specifications

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [in-toto](technologies/in-toto.md) | Apache-2.0 (attestations) | CNCF | N/A | Can another verifier read the signed claim? |
| [Machine Payments Protocol (MPP)](technologies/machine-payments-protocol-mpp.md) | Unknown | Stripe and Tempo (authors) | N/A | Can another payment provider honor the same request? |
| [Thou (Block)](technologies/thou.md) | Apache-2.0 | Block | Yes | Will a second agent honor rejected memories and restrictions? |
| [Workload Authorization Grant (WAG)](technologies/workload-authorization-grant-wag.md) | IETF Trust provisions | Individual Internet-Draft authors | Partial | Will another service trust an identity provider the owner runs or chooses? |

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
