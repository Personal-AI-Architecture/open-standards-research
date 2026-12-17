# Scheduling & Workflows

How do I run and recover unattended work?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [AsyncAPI v3.1](../technologies/asyncapi-v31.md) | Apache-2.0 † | AsyncAPI Initiative | N/A | Can another broker use the same bindings? |
| [CloudEvents](../technologies/cloudevents.md) | Apache-2.0 † | CNCF | N/A | Does the receiver preserve event attributes? |
| [iCalendar recurrence (RFC 5545)](../technologies/icalendar-recurrence-rfc-5545.md) | IETF terms, scope unchecked † | IETF | N/A | Will the schedule survive a time zone change? |
| [MCP Tasks extension](../technologies/mcp-tasks-extension.md) | Check revision † | MCP project | N/A | Can another client resume tracking a task? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [AsyncAPI v3.1](../technologies/asyncapi-v31.md) | specification | scheduling-workflows | unknown | candidate | Unknown |
| [CloudEvents](../technologies/cloudevents.md) | standard | scheduling-workflows | unknown | candidate | Unknown |
| [iCalendar recurrence (RFC 5545)](../technologies/icalendar-recurrence-rfc-5545.md) | standard | scheduling-workflows | unknown | candidate | Unknown |
| [MCP Tasks extension](../technologies/mcp-tasks-extension.md) | specification | scheduling-workflows | unknown | candidate | Unknown |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [durable-harness (Vercel Labs)](../technologies/durable-harness-vercel-labs.md) | Apache-2.0 † | Vercel Labs | Unknown | Can another host replay the execution log? |
| [LangGraph](../technologies/langgraph.md) | MIT framework, hosted terms separate † | LangChain | Unknown | Can another runtime read the checkpoints? |
| [Temporal](../technologies/temporal.md) | MIT server, cloud separate † | Temporal Technologies | Unknown | Can in-flight work move to a new server? |
| [Vercel Workflow SDK](../technologies/vercel-workflow-sdk.md) | Apache-2.0 † | Vercel | Yes | Can you resume workflows on a self-hosted backend? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [durable-harness (Vercel Labs)](../technologies/durable-harness-vercel-labs.md) | library | agent-frameworks | unknown | candidate | Unknown |
| [LangGraph](../technologies/langgraph.md) | framework, runtime | agent-frameworks | compared | watching | Unknown |
| [Temporal](../technologies/temporal.md) | runtime | scheduling-workflows | unknown | candidate | Unknown |
| [Vercel Workflow SDK](../technologies/vercel-workflow-sdk.md) | library | scheduling-workflows | unknown | candidate | Unknown |

</details>

## Commercial and proprietary alternatives

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Vercel Schedules (public beta)](../technologies/vercel-schedules-public-beta.md) | Proprietary service † | Vercel | Unknown | Can you export schedules and retry settings? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Vercel Schedules (public beta)](../technologies/vercel-schedules-public-beta.md) | commercial-service | scheduling-workflows | unknown | candidate | Unknown |

</details>

## Pending classification

Mixed or incomplete evidence. These entries stay outside the open directory until reviewed.

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [DBOS and Restate](../technologies/dbos-and-restate.md) | DBOS Python MIT, Restate BSL 1.1 † | DBOS and Restate | Unknown | Which server uses require a separate license? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [DBOS and Restate](../technologies/dbos-and-restate.md) | runtime | scheduling-workflows | unknown | candidate | Unknown |

</details>
<!-- end -->
