---
id: vercel-ai-gateway
name: Vercel AI Gateway
summary: Vercel's hosted service that routes model requests to many providers, with bring-your-own-key support ([docs](https://vercel.com/docs/ai-gateway)).
categories:
- models-inference
- hosting-deployment
types:
- commercial-service
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: Proprietary hosted service ([docs](https://vercel.com/docs/ai-gateway)). SDK license not rechecked.
directory:
  section: alternatives
  terms: Proprietary service
  steward: Vercel
  portability: Can you retain model routing rules on another gateway?
self_hostable: 'no'
last_reviewed: null
use_cases:
- id: models-inference
  research_status: unknown
  braindrive_status: candidate
  reason: Optional hosted model routing for block 19. A local client can call it, but that does not make it self-hosted. It is not automatically better than BrainDrive's existing routes (BrainDrive Models, OpenRouter, Ollama). Never silently change provider, privacy or spending terms; local-only data never falls back to it. Its budgets are an extra guard, not the whole task allowance. Building blocks 19, 14. [docs](https://vercel.com/docs/ai-gateway)
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-ai-gateway
- id: ref-1
  url: https://vercel.com/docs/ai-gateway
---

# Vercel AI Gateway

<!-- view -->
[models-inference](../categories/models-inference.md) · [hosting-deployment](../categories/hosting-deployment.md)

Vercel's hosted service that routes model requests to many providers, with bring-your-own-key support ([docs](https://vercel.com/docs/ai-gateway)).

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Vercel AI Gateway](../technologies/vercel-ai-gateway.md) | commercial-service | models-inference | unknown | candidate | Unknown |

**models-inference** — Optional hosted model routing for block 19. A local client can call it, but that does not make it self-hosted. It is not automatically better than BrainDrive's existing routes (BrainDrive Models, OpenRouter, Ollama). Never silently change provider, privacy or spending terms; local-only data never falls back to it. Its budgets are an extra guard, not the whole task allowance. Building blocks 19, 14. [docs](https://vercel.com/docs/ai-gateway)

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#vercel-ai-gateway) · [ref-1](https://vercel.com/docs/ai-gateway)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**License.** Proprietary hosted service ([docs](https://vercel.com/docs/ai-gateway)). SDK license not rechecked.

**Who's behind it.** Vercel ([docs](https://vercel.com/docs/ai-gateway)).

**Original classification** — 2. Leading candidate · Consider · BrainDrive phases 2
