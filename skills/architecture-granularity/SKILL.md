---
name: architecture-granularity
description: Use when deciding or reviewing system decomposition, service boundaries, monolith versus microservices, a split or merge of services, or a suspected distributed monolith.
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

- Start from the forces, never from the pattern. For each pair of subdomains or modules in question, decide together or separate by weighing both kinds of force (microservices.io, "About dark energy and dark matter", 2023-03-26):
  - Forces to split (dark energy): simple components, team autonomy, a fast deployment pipeline, different technology stacks, different resource, availability, or security needs.
  - Forces to keep together (dark matter): simple interactions, efficient interactions (few round trips, small payloads), ACID transactions instead of sagas, low runtime coupling, low design-time coupling (no lockstep changes).
  Name the forces that apply to each pair, with evidence from the system, then choose. A split that serves no named split force, or that breaks a keep-together force without paying for it, is rejected.
- The default direction is the smallest number of deployable units that meets the targets. Split when a named force demands it, not for fashion or "future scale".
- Mix on purpose. A modular monolith core with a few services or microservices at the edge (a spiky workload, a separate compliance boundary, a team that ships independently) is a valid design.
- Decompose by business capability or by subdomain (DDD), not by technical layer. A boundary that needs a distributed transaction on every request is the wrong boundary.
- Moving between granularities is a decision with an exit path. Prefer the Strangler Application and Anti-corruption layer for migration, in both directions. Merging services back into a monolith is legitimate.
- A distributed monolith (many deployables, shared database, lockstep releases) has the costs of microservices and the benefits of neither. Flag it as a Blocker in a review.
- Record the granularity choice per part as an ADR draft, with the forces, the alternatives, and the trigger that would change it.

## Pattern groups for distributed designs

When the design uses services or microservices, read `references/distributed-patterns.md`, address each relevant pattern group in it (boundaries, data, messaging, communication, external API, discovery, reliability, security, observability, deployment, cross-cutting, testing, UI), and say which groups you did not need.

Each pattern adopted brings a cost the design must pay for (a message broker, a tracing stack, a contract test pipeline). Include that cost in the options comparison.
