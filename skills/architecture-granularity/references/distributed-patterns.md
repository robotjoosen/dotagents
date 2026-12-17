# Pattern groups for distributed designs

Pattern names from https://microservices.io/patterns/index.html (checked 2026-12-17). Open a pattern's page before relying on its detail.

| Concern | Patterns to consider |
| --- | --- |
| Service boundaries | Decompose by business capability, Decompose by subdomain, Self-contained service, Service per team |
| Data and consistency | Database per service (avoid Shared database unless justified), Saga, Command-side replica, API Composition, CQRS, Domain event, Event sourcing |
| Reliable messaging | Transactional outbox, Transaction log tailing, Polling publisher, Idempotent consumer |
| Communication | Remote procedure invocation, Messaging, Domain-specific protocol |
| External API | API gateway, Backend for front-end |
| Discovery | Client-side discovery, Server-side discovery, Service registry, Self registration, 3rd party registration (often the platform supplies them) |
| Reliability | Circuit breaker; plus timeouts and retries, which need an Idempotent consumer |
| Security | Access token carrying identity between services |
| Observability | Log aggregation, Application metrics, Distributed tracing, Exception tracking, Health check API, Audit logging, Log deployments and changes |
| Deployment | Service instance per container, Serverless deployment, Service deployment platform |
| Cross-cutting | Microservice chassis, Service template, Externalized configuration |
| Testing | Consumer-driven contract test, Consumer-side contract test, Service component test |
| UI | Server-side page fragment composition, Client-side UI composition |

