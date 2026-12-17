---
name: architecture-granularity
description: Choosing monolith, service, or microservice per part of a system from named forces, after Chris Richardson's microservices.io pattern language - granularity table, choosing rules, migration paths, the distributed-monolith smell, and the pattern groups a distributed design must address. Use when deciding or reviewing system decomposition, service boundaries, or a move between granularities.
---

# Architecture granularity

Source: Chris Richardson, *microservices.io* pattern language (https://microservices.io/patterns/index.html). Use its vocabulary and its pattern names. Open a pattern's page before you rely on its detail.

Three granularities, large to small. None is the default and none is the goal.

| Granularity | What it is | Fits when | Costs |
| --- | --- | --- | --- |
| Monolith | One deployable unit. Build it modular inside, with enforced module boundaries. | Small team, unclear domain boundaries, early product, simple scaling, low operational maturity | One deploy and one scaling unit, wide blast radius, build and test time grows, technology is shared |
| Service | A coarse-grained, independently deployable unit around a bounded context or business capability, usually owned by one team, often with its own data store | Clear bounded contexts, a few teams, different change or scaling rates, boundaries that must be enforced beyond code | Network calls, versioned contracts, distributed data and operations, but a moderate number of moving parts |
| Microservice | A small, loosely coupled, independently deployable unit with a single responsibility and a private database | Many teams needing independent deploy and scaling, a mature domain model, strong platform and observability, a real need for fine-grained scaling or isolation | Distributed transactions and consistency (Saga), query complexity (API Composition, CQRS), operational load, many pipelines, latency, testing across contracts |

## Rules for choosing

- Start from the forces: team size and structure, domain clarity, rate of change, scaling and availability needs, data consistency needs, deployment maturity. Name them, then choose. Do not start from the pattern.
- The default direction is the smallest number of deployable units that meets the targets. Split when a named force demands it, not for fashion or "future scale".
- Mix on purpose. A modular monolith core with a few services or microservices at the edge (a spiky workload, a separate compliance boundary, a team that ships independently) is a valid design.
- Decompose by business capability or by subdomain (DDD), not by technical layer. A boundary that needs a distributed transaction on every request is the wrong boundary.
- Moving between granularities is a decision with an exit path. Prefer the Strangler Application and Anti-corruption layer for migration, in both directions. Merging services back into a monolith is legitimate.
- A distributed monolith (many deployables, shared database, lockstep releases) has the costs of microservices and the benefits of neither. Flag it as a Blocker in a review.
- Record the granularity choice per part as an ADR draft, with the forces, the alternatives, and the trigger that would change it.

## Pattern groups for distributed designs

When the design uses services or microservices, address the relevant groups, and say which you did not need:

| Concern | Patterns to consider |
| --- | --- |
| Service boundaries | Decompose by business capability, Decompose by subdomain, Self-contained service, Service per team |
| Data and consistency | Database per service (avoid Shared database unless justified), Saga, Command-side replica, API Composition, CQRS, Domain event, Event sourcing |
| Reliable messaging | Transactional outbox, Transaction log tailing, Polling publisher, Idempotent consumer |
| Communication | Remote procedure invocation, Messaging, Domain-specific protocol |
| External API | API gateway, Backend for front-end |
| Discovery | Client-side or server-side discovery, Service registry (often the platform supplies it) |
| Reliability | Circuit breaker, timeouts, retries with idempotency |
| Security | Access token carrying identity between services |
| Observability | Log aggregation, Application metrics, Distributed tracing, Exception tracking, Health check API, Audit logging, Log deployments and changes |
| Deployment | Service instance per container, Serverless deployment, Service deployment platform |
| Cross-cutting | Microservice chassis, Service template, Externalized configuration |
| Testing | Consumer-driven contract test, Consumer-side contract test, Service component test |
| UI | Server-side page fragment composition, Client-side UI composition |

Each pattern adopted brings a cost the design must pay for (a message broker, a tracing stack, a contract test pipeline). Include that cost in the options comparison. In sovereign contexts, each such dependency (broker, registry, tracing backend, gateway) also gets a sovereignty rating against the EU Cloud Sovereignty Framework objectives.
