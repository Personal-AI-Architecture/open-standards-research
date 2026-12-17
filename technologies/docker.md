---
id: docker
name: Docker (with OCI and sandbox providers)
summary: Containers. Docker Engine's open source is the Moby project. The OCI image spec sets the image format, and Dev Containers sets how a container becomes a dev environment.
categories:
- permissions-security
- sandboxes-execution
- hosting-deployment
types:
- runtime
licenses:
- scope: original assessment
  identifier: null
  verification: unverified
  note: 'Moby (Docker Engine upstream) is Apache 2.0 ([repo](https://github.com/moby/moby)). The OCI image spec is Apache 2.0 ([repo](https://github.com/opencontainers/image-spec)). The Dev Containers spec is CC-BY-4.0 ([repo](https://github.com/devcontainers/spec)). Docker Desktop is not described as open source; it is free for personal use and for companies under 250 employees and $10M revenue, and paid above that ([Docker docs](https://docs.docker.com/subscription/desktop-license/)). Sandbox providers:
    not covered here.'
directory:
  section: implementations
  terms: Moby Apache-2.0, Desktop separate
  steward: Docker (Moby)
  portability: Can another runtime run the same OCI image?
self_hostable: unknown
last_reviewed: null
use_cases:
- id: deployment
  research_status: unknown
  braindrive_status: in-use
  reason: The source reports BrainDrive running in Docker.
  reconsider_when: null
  evidence:
  - legacy
- id: untrusted-code
  research_status: unknown
  braindrive_status: candidate
  reason: Isolation for third-party code still needs testing.
  reconsider_when: null
  evidence:
  - legacy
sources:
- id: legacy
  url: https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#docker-with-oci-and-sandbox-providers
- id: ref-1
  url: https://github.com/moby/moby
- id: ref-2
  url: https://github.com/opencontainers/image-spec
- id: ref-3
  url: https://github.com/devcontainers/spec
- id: ref-4
  url: https://docs.docker.com/subscription/desktop-license/
- id: ref-5
  url: https://opencontainers.org/about/overview/
---

# Docker (with OCI and sandbox providers)

<!-- view -->
[permissions-security](../categories/permissions-security.md) · [sandboxes-execution](../categories/sandboxes-execution.md) · [hosting-deployment](../categories/hosting-deployment.md)

Containers. Docker Engine's open source is the Moby project. The OCI image spec sets the image format, and Dev Containers sets how a container becomes a dev environment.

| Technology | Type | Use case | Research | BrainDrive | Reviewed |
|---|---|---|---|---|---|
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | runtime | deployment | unknown | in-use | Unknown |
| [Docker (with OCI and sandbox providers)](../technologies/docker.md) | runtime | untrusted-code | unknown | candidate | Unknown |

**deployment** — The source reports BrainDrive running in Docker.

**untrusted-code** — Isolation for third-party code still needs testing.

Sources — [legacy](https://github.com/Personal-AI-Architecture/open-standards-research/blob/58b1032c2918a815ac0e4f9caaeab6e7d4af4fff/standards-and-frameworks.md#docker-with-oci-and-sandbox-providers) · [ref-1](https://github.com/moby/moby) · [ref-2](https://github.com/opencontainers/image-spec) · [ref-3](https://github.com/devcontainers/spec) · [ref-4](https://docs.docker.com/subscription/desktop-license/) · [ref-5](https://opencontainers.org/about/overview/)

[All topics](../README.md) · [Method](../methodology.md)
<!-- end -->

## Original research

**Where it could help us.** BrainDrive already runs in Docker as well as on the desktop, so Docker is where we start; whether it alone is a strong enough sandbox for other people's code in 2b is still to evaluate. Packages workers, runs a self-host route, and is the packaging for hosted exit. As a sandbox it covers packaged apps with code of their own (other than our default apps), with no internet by default. Screen-only apps and apps from elsewhere do not run in it. Building blocks 3, 13.

**License.** Moby (Docker Engine upstream) is Apache 2.0 ([repo](https://github.com/moby/moby)). The OCI image spec is Apache 2.0 ([repo](https://github.com/opencontainers/image-spec)). The Dev Containers spec is CC-BY-4.0 ([repo](https://github.com/devcontainers/spec)). Docker Desktop is not described as open source; it is free for personal use and for companies under 250 employees and $10M revenue, and paid above that ([Docker docs](https://docs.docker.com/subscription/desktop-license/)). Sandbox providers: not covered here.

**Who's behind it.** Docker created Moby and uses it as the upstream for its product; it earns from Docker Desktop subscriptions for larger organizations. OCI works under the Linux Foundation ([site](https://opencontainers.org/about/overview/)). The Dev Containers spec is copyrighted by Microsoft ([repo](https://github.com/devcontainers/spec)).

**Original classification** — 1. Starting with · Use as is (BrainDrive already runs in Docker); as the sandbox for other people's code, still to evaluate · BrainDrive phases 2, 4, 5, 7
