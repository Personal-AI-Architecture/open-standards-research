# Observability & Evals

How do I measure behavior, cost and reliability?

<!-- view -->
[Open directory](../directory.md) · [All topics](../README.md) · [Method](../methodology.md)

Entries are alphabetical within each section. License notes marked † come from earlier research and still need verification. Stewardship reflects the linked records. [How to read the tables](../methodology.md#directory-sections)

## Open standards and protocols

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [OpenTelemetry](../technologies/opentelemetry.md) | Apache-2.0 (spec) † | CNCF | N/A | Can you switch collectors without losing traces? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [OpenTelemetry](../technologies/opentelemetry.md) | standard | observability-evals | unknown | candidate | Unknown |

</details>

## Open-source implementations

| Technology | License or terms | Steward | Self-host | Portability and lock-in |
|---|---|---|---|---|
| [Agent Eval (Vercel Labs)](../technologies/agent-eval-vercel-labs.md) | MIT † | Vercel Labs | Yes | Can the evaluations run on local Docker? |
| [Inspect AI](../technologies/inspect-ai.md) | MIT † | UK AI Security Institute and Meridian Labs | Yes | Can another sandbox run the evaluation? |
| [Pydantic Evals](../technologies/pydantic-evals.md) | MIT † | Pydantic | Unknown | Are test cases usable outside this framework? |

<details>
<summary>Research status and BrainDrive decisions by use case</summary>

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Agent Eval (Vercel Labs)](../technologies/agent-eval-vercel-labs.md) | tool | observability-evals | unknown | candidate | Unknown |
| [Inspect AI](../technologies/inspect-ai.md) | framework | observability-evals | unknown | candidate | Unknown |
| [Pydantic Evals](../technologies/pydantic-evals.md) | framework | observability-evals | unknown | candidate | Unknown |

</details>
<!-- end -->
