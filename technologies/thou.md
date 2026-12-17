---
id: thou
name: Thou (Block)
summary: An experimental protocol for sharing a personal profile across AI agents while the owner controls what agents remember and which actions they must block.
types: [protocol]
categories: [memory-storage, permissions-security]
licenses:
  - scope: Protocol and reference implementation
    identifier: Apache-2.0
    verification: verified
    note: The repository publishes both under the Apache License 2.0.
directory:
  section: emerging
  terms: Apache-2.0
  steward: Block
  portability: Will a second agent honor rejected memories and restrictions?
self_hostable: 'yes'
last_reviewed: '2026-12-16'
use_cases:
  - id: portable-personal-context
    research_status: researched
    braindrive_status: watching
    reason: The owner can edit a local profile and take it to another agent. An agent that infers a preference must propose the exact change for review before adding it to the profile.
    reconsider_when: Test whether two agents can share approved context, honor a refusal and stop recalling the profile when the owner switches memory off.
    evidence: [project, host, store, paa-gateway]
  - id: standing-restrictions
    research_status: researched
    braindrive_status: watching
    reason: An owner can block a tool across sessions. The restriction stays in force when personal memory is off, and a saved preference cannot grant permission to act.
    reconsider_when: Test whether Auth can enforce the same restriction when the owner changes tools or providers and report any gaps in coverage.
    evidence: [host, store, implementation, paa-auth]
sources:
  - id: project
    url: https://github.com/block/thou
    accessed: '2026-12-16'
  - id: host
    url: https://github.com/block/thou/blob/4eccfa898cce9e55f986f1b368c10cee616b599c/protocol/HOST.md
    accessed: '2026-12-16'
  - id: store
    url: https://github.com/block/thou/blob/4eccfa898cce9e55f986f1b368c10cee616b599c/protocol/STORE.md
    accessed: '2026-12-16'
  - id: implementation
    url: https://github.com/block/thou/blob/4eccfa898cce9e55f986f1b368c10cee616b599c/layer/README.md
    accessed: '2026-12-16'
  - id: license
    url: https://github.com/block/thou/blob/4eccfa898cce9e55f986f1b368c10cee616b599c/LICENSE
    accessed: '2026-12-16'
  - id: paa-gateway
    url: https://github.com/Personal-AI-Architecture/the-architecture/blob/387f3e021f3ae595ffe171aed51ba5be8ecf08a5/architecture/gateway-spec.md
    accessed: '2026-12-16'
  - id: paa-auth
    url: https://github.com/Personal-AI-Architecture/the-architecture/blob/387f3e021f3ae595ffe171aed51ba5be8ecf08a5/architecture/auth-spec.md
    accessed: '2026-12-16'
---

# Thou (Block)

<!-- view -->
[memory-storage](../categories/memory-storage.md) · [permissions-security](../categories/permissions-security.md)

An experimental protocol for sharing a personal profile across AI agents while the owner controls what agents remember and which actions they must block.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Thou (Block)](../technologies/thou.md) | protocol | portable-personal-context | researched | watching | 2026-12-16 |
| [Thou (Block)](../technologies/thou.md) | protocol | standing-restrictions | researched | watching | 2026-12-16 |

**portable-personal-context** — The owner can edit a local profile and take it to another agent. An agent that infers a preference must propose the exact change for review before adding it to the profile.

**Reconsideration** — Test whether two agents can share approved context, honor a refusal and stop recalling the profile when the owner switches memory off.

**standing-restrictions** — An owner can block a tool across sessions. The restriction stays in force when personal memory is off, and a saved preference cannot grant permission to act.

**Reconsideration** — Test whether Auth can enforce the same restriction when the owner changes tools or providers and report any gaps in coverage.

Sources — [project](https://github.com/block/thou) · [host](https://github.com/block/thou/blob/4eccfa898cce9e55f986f1b368c10cee616b599c/protocol/HOST.md) · [store](https://github.com/block/thou/blob/4eccfa898cce9e55f986f1b368c10cee616b599c/protocol/STORE.md) · [implementation](https://github.com/block/thou/blob/4eccfa898cce9e55f986f1b368c10cee616b599c/layer/README.md) · [license](https://github.com/block/thou/blob/4eccfa898cce9e55f986f1b368c10cee616b599c/LICENSE) · [paa-gateway](https://github.com/Personal-AI-Architecture/the-architecture/blob/387f3e021f3ae595ffe171aed51ba5be8ecf08a5/architecture/gateway-spec.md) · [paa-auth](https://github.com/Personal-AI-Architecture/the-architecture/blob/387f3e021f3ae595ffe171aed51ba5be8ecf08a5/architecture/auth-spec.md)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Ownership and tradeoffs

An agent might notice that you regularly ask for short answers. Under Thou, it can propose “I prefer short answers.” You can edit, accept or reject that wording. Even after you accept it, you can ask for a detailed answer today. A standing restriction such as “Stop using email for me” works differently. A later request to send an email leaves the restriction in place until you lift it.

The owner can open `~/.me/me.md` in a text editor and keep it after removing the agent. Enforcement depends on each host. Block reports testing tool blocking in Claude Code. The reference implementation also includes hooks for Codex and goose, where the same blocking behavior remains unverified. No host claims full conformance.

## Open questions

- **Conversation history.** The Personal AI Architecture (PAA) Gateway saves tool results. Thou’s host contract (H1.3) forbids a host from keeping its own durable copy of the profile. How could an agent use the profile for one session without saving a copy in the transcript?
- **Permissions.** PAA delegates permission decisions to Auth. If an owner blocks email in `rules.md` and later changes email tools, how can Auth verify that the new tool is covered before it runs?
