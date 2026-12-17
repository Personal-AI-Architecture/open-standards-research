# Interactive Apps

How can interactive experiences travel between hosts?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [A2UI (Google)](../technologies/a2ui-google.md) | Apache-2.0 † | A2UI project | N/A | Which components can both hosts render? |
| [Adaptive Cards](../technologies/adaptive-cards.md) | MIT † | Microsoft | N/A | Which card actions depend on the host? |
| [AG-UI](../technologies/ag-ui.md) | MIT † | CopilotKit | N/A | Can a different frontend replay the same events? |
| [MCP Apps](../technologies/mcp-apps.md) | Apache-2.0 and legacy MIT † | MCP project | N/A | Can another host render the same app safely? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [A2UI (Google)](../technologies/a2ui-google.md) | specification | interactive-apps | unknown | candidate | Unknown |
| [Adaptive Cards](../technologies/adaptive-cards.md) | specification | interactive-apps | unknown | watching | Unknown |
| [AG-UI](../technologies/ag-ui.md) | protocol | interactive-apps | unknown | candidate | Unknown |
| [MCP Apps](../technologies/mcp-apps.md) | specification | interactive-apps | unknown | unknown | Unknown |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [AI SDK UI (Vercel)](../technologies/ai-sdk-ui-vercel.md) | Apache-2.0 † | Vercel | Unknown | Can the UI consume another backend’s stream? |
| [Chat SDK (Vercel)](../technologies/chat-sdk-vercel.md) | MIT † | Vercel | Unknown | Which actions depend on the chat platform? |
| [json-render (Vercel Labs)](../technologies/json-render-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Which components must another host implement? |
| [MCP-UI](../technologies/mcp-ui.md) | Open source, terms unchecked † | Community | Unknown | Does the next host support the same UI resources? |
| [Streamdown](../technologies/streamdown.md) | Apache-2.0 † | Vercel | Unknown | Will another renderer display the same Markdown? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [AI SDK UI (Vercel)](../technologies/ai-sdk-ui-vercel.md) | library | interactive-apps | unknown | candidate | Unknown |
| [Chat SDK (Vercel)](../technologies/chat-sdk-vercel.md) | library | tools-connections | unknown | candidate | Unknown |
| [json-render (Vercel Labs)](../technologies/json-render-vercel-labs.md) | library | interactive-apps | unknown | candidate | Unknown |
| [MCP-UI](../technologies/mcp-ui.md) | library | interactive-apps | unknown | candidate | Unknown |
| [Streamdown](../technologies/streamdown.md) | library | interactive-apps | unknown | watching | Unknown |

</details>
<!-- end -->
