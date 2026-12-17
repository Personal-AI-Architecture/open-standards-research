# Agent Frameworks

How should I build and run agents?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

[Compare options](../comparisons/agent-frameworks.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Open Agent Spec (Oracle)](../technologies/open-agent-spec-oracle.md) | Apache-2.0 † | Oracle | N/A | Can a second runtime execute the same agent? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Open Agent Spec (Oracle)](../technologies/open-agent-spec-oracle.md) | specification | agent-frameworks | unknown | unknown | Unknown |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [AI SDK 7 HarnessAgent (Vercel)](../technologies/ai-sdk-7-harnessagent-vercel.md) | Open source, terms unchecked † | Vercel | Unknown | What state survives a change of harness? |
| [CrewAI](../technologies/crewai.md) | MIT framework † | CrewAI | Unknown | Which features require the managed suite? |
| [durable-harness (Vercel Labs)](../technologies/durable-harness-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Can another host replay the execution log? |
| [Eve](../technologies/eve.md) | Apache-2.0 † | Vercel | Unknown | Which runtime services must you replace? |
| [fx / libfx (Vercel Labs)](../technologies/fx-libfx-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Can you reuse tools outside the embedded agent? |
| [Google ADK](../technologies/google-adk.md) | Apache-2.0 † | Google | Unknown | Will the same skills load in another framework? |
| [LangGraph](../technologies/langgraph.md) | MIT framework, hosted terms separate † | LangChain | Unknown | Can another runtime read the checkpoints? |
| [Mastra](../technologies/mastra.md) | Apache-2.0 core, enterprise separate † | Mastra maintainers | Yes | Which workflows depend on enterprise features? |
| [Microsoft Agent Framework](../technologies/microsoft-agent-framework.md) | MIT † | Microsoft | Unknown | Can you run the agent outside its hosted environment? |
| [Open Agents (Vercel)](../technologies/open-agents-vercel.md) | MIT † | Vercel Labs | Unknown | What would replacing the sandbox require? |
| [OpenAI Agents API and SDK](../technologies/openai-agents.md) | MIT Python SDK, API separate † | OpenAI | Unknown | Which features depend on hosted APIs? |
| [OpenCode](../technologies/opencode.md) | MIT † | Anomaly | Unknown | Which tools and preferences move with the project? |
| [OpenHands](../technologies/openhands.md) | MIT † | Unknown | Unknown | Can a second runtime reuse the workspace? |
| [PydanticAI](../technologies/pydanticai.md) | MIT † | Pydantic | Unknown | Can the same tool definitions work in another runtime? |
| [Strands Agents (AWS)](../technologies/strands.md) | Apache-2.0 † | AWS | Unknown | Which agent features depend on the harness? |
| [Vercel AI SDK (core tool and model primitives)](../technologies/vercel-ai-sdk-core-tool-and-model-primitives.md) | Apache-2.0 † | Vercel | Unknown | Which provider-specific options need translation? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [AI SDK 7 HarnessAgent (Vercel)](../technologies/ai-sdk-7-harnessagent-vercel.md) | framework | agent-frameworks | unknown | candidate | Unknown |
| [CrewAI](../technologies/crewai.md) | framework | agent-frameworks | compared | watching | Unknown |
| [durable-harness (Vercel Labs)](../technologies/durable-harness-vercel-labs.md) | library | agent-frameworks | unknown | candidate | Unknown |
| [Eve](../technologies/eve.md) | framework | agent-frameworks | compared | candidate | Unknown |
| [fx / libfx (Vercel Labs)](../technologies/fx-libfx-vercel-labs.md) | library | agent-frameworks | unknown | candidate | Unknown |
| [Google ADK](../technologies/google-adk.md) | framework | agent-frameworks | compared | watching | Unknown |
| [LangGraph](../technologies/langgraph.md) | framework, runtime | agent-frameworks | compared | watching | Unknown |
| [Mastra](../technologies/mastra.md) | framework | agent-frameworks | unknown | candidate | Unknown |
| [Microsoft Agent Framework](../technologies/microsoft-agent-framework.md) | framework | agent-frameworks | compared | watching | Unknown |
| [Open Agents (Vercel)](../technologies/open-agents-vercel.md) | tool | agent-frameworks | unknown | candidate | Unknown |
| [OpenAI Agents API and SDK](../technologies/openai-agents.md) | framework | agent-frameworks | compared | watching | Unknown |
| [OpenCode](../technologies/opencode.md) | tool | agent-frameworks | unknown | candidate | Unknown |
| [OpenHands](../technologies/openhands.md) | framework | agent-frameworks | unknown | candidate | Unknown |
| [PydanticAI](../technologies/pydanticai.md) | framework | agent-frameworks | compared | candidate | Unknown |
| [Strands Agents (AWS)](../technologies/strands.md) | framework | agent-frameworks | compared | candidate | Unknown |
| [Vercel AI SDK (core tool and model primitives)](../technologies/vercel-ai-sdk-core-tool-and-model-primitives.md) | library | models-inference | unknown | candidate | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Claude Agent SDK](../technologies/claude-agent-sdk.md) | MIT repo, commercial use terms † | Anthropic | Unknown | Which capabilities require the Claude service? |
| [Claude Code (wrapping)](../technologies/claude-code-wrapping.md) | Proprietary † | Anthropic | Unknown | Can another coding agent take over the workspace? |
| [Claude Managed Agents](../technologies/claude-managed-agents.md) | Proprietary service † | Anthropic | Unknown | Can you move sessions to another provider? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Claude Agent SDK](../technologies/claude-agent-sdk.md) | library | agent-frameworks | unknown | candidate | Unknown |
| [Claude Code (wrapping)](../technologies/claude-code-wrapping.md) | tool | agent-frameworks | unknown | candidate | Unknown |
| [Claude Managed Agents](../technologies/claude-managed-agents.md) | commercial-service | agent-frameworks | unknown | set-aside | Unknown |

</details>
<!-- end -->
