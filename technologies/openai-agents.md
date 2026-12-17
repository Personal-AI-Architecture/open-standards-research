---
id: openai-agents
name: OpenAI Agents API and SDK
summary: OpenAI's agent SDK. No hosted managed-agent runtime was found as of the landscape. Its sandbox agents hand off to other providers (Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel), and a Temporal extension adds durability.
categories:
- agent-frameworks
- sandboxes-execution
types:
- framework
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: The Python SDK is MIT ([repo](https://github.com/openai/openai-agents-python)). The hosted OpenAI API is a proprietary service.
directory:
  section: implementations
  terms: MIT Python SDK, API separate
  steward: OpenAI
  portability: Which features depend on hosted APIs?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: agent-frameworks
  research_status: compared
  braindrive_status: watching
  reason: A possible worker loop or sandbox route. Building blocks 1, 3, 7. [repo](https://github.com/openai/openai-agents-python)
  reconsider_when: null
  evidence:
  - legacy
  - comparison
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#openai-agents-api-and-sdk
- id: ref-1
  url: https://github.com/openai/openai-agents-python
- id: comparison
  url: ../comparisons/agent-frameworks.md
---

# OpenAI Agents API and SDK

<!-- view -->
[agent-frameworks](../categories/agent-frameworks.md) · [sandboxes-execution](../categories/sandboxes-execution.md) · [Compare options](../comparisons/agent-frameworks.md)

OpenAI's agent SDK. No hosted managed-agent runtime was found as of the landscape. Its sandbox agents hand off to other providers (Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel), and a Temporal extension adds durability.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [OpenAI Agents API and SDK](../technologies/openai-agents.md) | framework | agent-frameworks | compared | watching | Unknown |

**agent-frameworks** — A possible worker loop or sandbox route. Building blocks 1, 3, 7. [repo](https://github.com/openai/openai-agents-python)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#openai-agents-api-and-sdk) · [ref-1](https://github.com/openai/openai-agents-python) · [comparison](../comparisons/agent-frameworks.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** The Python SDK is MIT ([repo](https://github.com/openai/openai-agents-python)). The hosted OpenAI API is a proprietary service.

**Who's behind it.** OpenAI ([repo](https://github.com/openai/openai-agents-python)).

**Original classification** — 3. If needed · Consider · BrainDrive phases 5
