# Tools & Connections

How can my AI use outside services?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [MCP (Model Context Protocol)](../technologies/mcp.md) | Apache-2.0 and legacy MIT † | Agentic AI Foundation | N/A | Which tools work unchanged in another host? |
| [MCP authorization](../technologies/mcp-authorization.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Can the owner reconnect through a new client? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [MCP (Model Context Protocol)](../technologies/mcp.md) | protocol | tools-connections | unknown | unknown | Unknown |
| [MCP authorization](../technologies/mcp-authorization.md) | specification | tools-connections | unknown | candidate | Unknown |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [agent-browser and agent-desktop (Vercel Labs)](../technologies/agent-browser-and-agent-desktop-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Which actions depend on a particular desktop? |
| [agentgateway](../technologies/agentgateway.md) | Apache-2.0 † | Linux Foundation | Unknown | Can a replacement gateway enforce the same policies? |
| [Chat SDK (Vercel)](../technologies/chat-sdk-vercel.md) | MIT † | Vercel | Unknown | Which actions depend on the chat platform? |
| [Docker MCP Gateway](../technologies/docker-mcp-gateway.md) | MIT † | Docker | Unknown | Can server profiles move to another gateway? |
| [IBM ContextForge](../technologies/ibm-contextforge.md) | Apache-2.0 † | IBM | Unknown | Can you export gateway rules and tool registrations? |
| [MCP reference servers (Filesystem and Git)](../technologies/mcp-reference-servers-filesystem-and-git.md) | Apache-2.0 and legacy MIT † | MCP steering group | Unknown | Can you preserve file access limits on a new host? |
| [MCP SDKs (TypeScript and Python)](../technologies/mcp-sdks-typescript-and-python.md) | TypeScript Apache-2.0 and MIT, Python MIT | MCP project | Unknown | Are tool schemas compatible across both SDKs? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [agent-browser and agent-desktop (Vercel Labs)](../technologies/agent-browser-and-agent-desktop-vercel-labs.md) | tool | tools-connections | unknown | candidate | Unknown |
| [agentgateway](../technologies/agentgateway.md) | tool | tools-connections | unknown | candidate | Unknown |
| [Chat SDK (Vercel)](../technologies/chat-sdk-vercel.md) | library | tools-connections | unknown | candidate | Unknown |
| [Docker MCP Gateway](../technologies/docker-mcp-gateway.md) | tool | tools-connections | unknown | candidate | Unknown |
| [IBM ContextForge](../technologies/ibm-contextforge.md) | software | tools-connections | unknown | watching | Unknown |
| [MCP reference servers (Filesystem and Git)](../technologies/mcp-reference-servers-filesystem-and-git.md) | tool | memory-storage | unknown | candidate | Unknown |
| [MCP SDKs (TypeScript and Python)](../technologies/mcp-sdks-typescript-and-python.md) | library | tools-connections | unknown | candidate | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Nango](../technologies/nango.md) | Elastic License 2.0 † | Nango | Partial | Which connections require the hosted service? |
| [Vercel Connect](../technologies/vercel-connect.md) | Proprietary service † | Vercel | Unknown | Which accounts need to be reconnected? |
| [Vercel MCP](../technologies/vercel-mcp.md) | Vercel AI Product Terms † | Vercel | Unknown | Which tools require a Vercel account? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Nango](../technologies/nango.md) | commercial-service, software | tools-connections | unknown | candidate | Unknown |
| [Vercel Connect](../technologies/vercel-connect.md) | commercial-service | tools-connections | unknown | candidate | Unknown |
| [Vercel MCP](../technologies/vercel-mcp.md) | software | tools-connections | unknown | watching | Unknown |

</details>
<!-- end -->
