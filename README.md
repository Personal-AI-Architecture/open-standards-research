# Open standards and software for user-owned AI

**What can you take with you when you switch AI systems?** Explore the standards that let different systems work together and the software you can run yourself.

[Browse the open directory](directory.md) · [Browse by problem](#browse-by-problem) · [Full research catalog](catalog.md)

| Start here | What to look for |
|---|---|
| [Open standards and protocols](directory.md#open-standards-and-protocols) | Can two independently built systems exchange the same data or use the same tools? |
| [Emerging open specifications](directory.md#emerging-open-specifications) | Which proposals address gaps in today's standards? |
| [Open-source implementations](directory.md#open-source-implementations) | What can you inspect, run and replace yourself? |

The [BrainDrive team](https://github.com/BrainDriveAI/BrainDrive) prioritizes open standards and technologies that preserve ownership, interoperability and freedom of choice. We also study [commercial and proprietary alternatives](catalog.md#commercial-and-proprietary-alternatives) to understand their capabilities, tradeoffs and gaps in open solutions. Inclusion does not imply endorsement.

Entries appear alphabetically within each section. [How we classify entries](methodology.md#directory-sections) · [Download the full catalog as JSON](generated/catalog.json)

## Browse by problem

- [Can I read, move and recover my data independently?](categories/memory-storage.md)
- [Can I switch between local and hosted models?](categories/models-inference.md)
- [How should I build and run agents?](categories/agent-frameworks.md)
- [How can I package capabilities for reuse across systems?](categories/skills-plugins.md)
- [How can my AI use outside services?](categories/tools-connections.md)
- [How can interactive experiences travel between hosts?](categories/interactive-apps.md)
- [Who controls identity, credentials and account connections?](categories/identity-authentication.md)
- [How do I limit and audit what an agent can do?](categories/permissions-security.md)
- [How can I isolate third-party code?](categories/sandboxes-execution.md)
- [How do I run and recover unattended work?](categories/scheduling-workflows.md)
- [How can independent systems exchange information and delegate work?](categories/ai-communication.md)
- [How do I find, verify and install capabilities?](categories/discovery-distribution.md)
- [How do builders bill and transact directly with customers?](categories/payments-commerce.md)
- [How do I measure behavior, cost and reliability?](categories/observability-evals.md)
- [Where can the owner run the system?](categories/hosting-deployment.md)
- [Who can change the rules and how can the community respond?](categories/governance.md)

## Compare options

- [Can I prove a skill without disclosing my full record?](comparisons/portable-credentials.md)
- [How can I bill for usage and keep a direct customer relationship?](comparisons/billing.md)
- [Which runtime should run a specialist agent?](comparisons/agent-frameworks.md)

[Comparisons](comparisons/README.md) · [Decisions](decisions/README.md) · [Experiments](experiments/README.md) · [Method](methodology.md)

## Follow the roadmap

These editorial groupings connect research to the [PAA roadmap](https://github.com/Personal-AI-Architecture/the-architecture/blob/main/ROADMAP.md). [Personal AI Architecture](https://personalaiarchitecture.org) specifies [architectural requirements](https://github.com/Personal-AI-Architecture/the-architecture). [BrainDrive product stages](https://github.com/BrainDriveAI/BrainDrive/blob/main/ROADMAP.md) and technology preferences are separate.

- **Own** — [Memory](categories/memory-storage.md), [models](categories/models-inference.md), [deployment](categories/hosting-deployment.md)
- **Benefit** — [Skills](categories/skills-plugins.md), [tools](categories/tools-connections.md)
- **Connect** — [Apps](categories/interactive-apps.md), [permissions](categories/permissions-security.md), [agents](categories/agent-frameworks.md)
- **Earn** — [Commerce](categories/payments-commerce.md), [discovery](categories/discovery-distribution.md)
- **Decentralize** — [Governance](categories/governance.md), [communication](categories/ai-communication.md)

## Contribute

[Review open questions](review.md) · [Migration notes](migration.md) · [Contribute](CONTRIBUTING.md) · [AI agent guide](AGENTS.md) · [Discuss](https://github.com/Personal-AI-Architecture/the-architecture/discussions)

## Build locally

Use Python 3.12 in a virtual environment. After installing dependencies, checks run offline.

```sh
python -m pip install -r requirements.txt
python scripts/library.py build
python scripts/library.py check
python -m unittest discover -s tests
python scripts/library.py audit --days 180
```

[MIT license](LICENSE)
