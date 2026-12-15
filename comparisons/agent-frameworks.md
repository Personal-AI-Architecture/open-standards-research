# Which runtime should run a specialist agent?

[Agent catalog](../categories/agent-frameworks.md) · [Experiment backlog](../experiments/README.md)

BrainDrive needs a specialist that can call approved tools without owning the user's files or replacing the main agent loop. A second implementation must resume work from the same owner folder. Compare local and hosted execution separately.

## Evidence matrix

| Option | Why evaluate it | What remains to prove |
|---|---|---|
| [Eve](../technologies/eve.md) | First TypeScript specialist candidate in the catalog. Node and hosted paths described. | Test tool approvals, independent storage and local deployment without platform services. |
| [PydanticAI](../technologies/pydanticai.md) | Python alternative. Original notes report 27 of 29 checks passing. | Recover the test report and rerun the two permission failures before relying on it. |
| [Strands](../technologies/strands.md) | Python and TypeScript candidate for a runtime switch. | Read the same folder with no conversion or hidden runtime state. |
| [LangGraph](../technologies/langgraph.md) | Branching and checkpoint recovery | Test whether checkpoints create a dependency outside owner memory. |
| [CrewAI](../technologies/crewai.md) | Role-based teams | Measure delegation overhead and verify permission boundaries. |
| [Microsoft Agent Framework](../technologies/microsoft-agent-framework.md) and [Google ADK](../technologies/google-adk.md) | Ecosystem-specific integrations | Identify a concrete integration benefit and repeat the test without hosted services. |
| [OpenAI Agents SDK](../technologies/openai-agents.md) | Worker and tool integration | Verify provider switching and isolation with the intended sandbox. |
| Minimal custom loop | Baseline for dependency and engineering cost | Measure work for retries, approvals, tracing and maintenance. No implementation assumed. |

## Ownership assessment

- **Limited — deployment, interoperability and effort.** Eve aligns with TypeScript. Python adds a runtime for a TypeScript host. The Strands language options make a useful portability test. Language support alone establishes no successful switch.
- **Concern — ownership.** The reported permission failures warrant investigation across implementations. Their presence alone cannot identify a framework defect.
- **Unknown — portability, replaceability, licensing, governance, maturity and economic independence.** Obtain reproducible switch results, verify each revision and compare hosted costs with local operation.

## Next experiment

Prototype Eve first for BrainDrive’s specialist. A Python team could reasonably start with PydanticAI. Use synthetic notes, one read tool, one approved write and one denied write. Run with a local fixture then a hosted model if authorized. Swap to Strands on the same directory. Require source reads before writes, preserved history and no denied write. Record runtime-specific changes and elapsed integration time. Revisit the shortlist if approvals fail or moving state needs a conversion service.
