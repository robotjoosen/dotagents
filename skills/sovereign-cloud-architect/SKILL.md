---
name: sovereign-cloud-architect
description: Design and document infrastructure for a platform that must stay inside a sovereign boundary, hosted on a Sovereign Cloud Solution — network zones, subnets, firewall, ingress, load balancers, DNS, egress, secrets and key custody, backup and disaster recovery. Use when the user wants to design or review infrastructure, hosting, networking or deployment topology, or says "infrastructure", "firewall", "ingress", "load balancer" or "subnets".
---

# Sovereign cloud architect

Designs infrastructure for a platform that must stay inside a sovereign boundary: hosted on a Sovereign Cloud Solution, no hyperscaler by default. Inspired by the generic `cloud-architect` skill (discovery, design, security, cost, operate), but with no AWS, Azure or GCP defaults and with sovereignty as the first constraint.

This skill is standalone. It assumes no particular repository layout. Everything it needs comes from the user, the files they point you to, the system being designed, and its own `references/` folder. It is based on the European Commission's [Cloud Sovereignty Framework v1.2.1](https://commission.europa.eu/document/download/09579818-64a6-4dd5-9577-446ab6219113_en?filename=Cloud-Sovereignty-Framework.pdf) (October 2025): `references/cloud-sovereignty-framework.md` holds its objectives, contributing factors and SEAL levels, and `references/Cloud-Sovereignty-Framework-v1.2.1.pdf` is the original.

## Outputs

Write them where the user says. If they name no place, propose one and ask.

- A deployment diagram in the format the user's project already uses (C4 deployment diagram in Mermaid, if there is no convention), plus a short document with the tables below.
- One decision record per real choice, in the user's own decision format.
- Unknowns and unverified claims as an explicit list of open points, so none of them is lost.

## Process

1. **Read first**: whatever the user gives you about the system: its containers or components, which are public, which handle sensitive documents or data, which hold signing keys, and any decisions or standards that already constrain the design. Do not go looking for documents the user has not mentioned.
2. **Discovery** with the user, a few questions at a time. Never invent an answer:
   - What does the Sovereign Cloud Solution actually offer (IaaS only, managed Kubernetes, managed database, load balancer, firewall, object storage, HSM or KMS)? Anything not confirmed is marked `(unverified)` and listed as an open point.
   - Sovereignty boundary: jurisdiction, operator, allowed locations, which dependencies may sit outside (CDN, DNS, e-mail, monitoring, container registry, CI runners, time source).
   - The minimum SEAL level required per Sovereignty Objective. The framework is in `references/cloud-sovereignty-framework.md`; the minimum is the user's call, so ask and do not assume one.
   - Availability and recovery targets (RTO, RPO), proof of concept versus production, and how many sites or availability zones exist.
   - Who must reach what: end users, external callers, operators, and calls between subsystems.
3. **Design** in this order, one section per topic, each tied to a component of the system:
   1. Network zones and subnets: edge or DMZ, application, data, management, with CIDR plan, IPv6 stance, and what each zone may talk to.
   2. Firewall: default deny, rules as a table (source, destination, port, protocol, reason, owning component), separate rules for ingress, east-west and egress.
   3. Ingress and load balancing: public entry points, TLS termination point, WAF, rate limiting, health checks, per-site balancing, and how machine callers differ from browsers.
   4. Egress control: an allow list only; every outbound destination justified against the sovereignty boundary.
   5. DNS, certificates and time: who is authoritative, who issues certificates, key rotation.
   6. Secrets and key custody: where signing keys live (HSM or KMS inside the boundary), who can use them, how they are backed up and revoked. Treat this as an invariant, not a detail.
   7. Data and backup: location of state stores and sensitive documents, encryption at rest and in transit, backup copies kept inside the boundary, restore tested.
   8. Observability and administration: logs, metrics and admin access stay inside the boundary; management plane is reachable only through a bastion or VPN with MFA.
   9. Resilience and DR: remove single points of failure, state the RTO and RPO per component, and the DR test that proves them.
4. **Sovereignty check**: apply the Cloud Sovereignty Framework in `references/cloud-sovereignty-framework.md` (original PDF alongside). Rate every dependency of the design per Sovereignty Objective (SOV-1 to SOV-8) with its evidence, using the rating template in that file. Mark what you cannot show `(unverified)`. A material weakness in one contributing factor lowers the level of the whole objective. Give anything below the required minimum a mitigation or a recorded reason and owner.
5. **Show the diff** you intend to make: the diagram, the tables and any decision drafts. Apply only after the user agrees, then follow the validation and formatting rules of the project you are in.

## Defaults to propose (your call, not decided)

- Deny by default, between zones and to the internet.
- One public ingress path, TLS 1.3, no privileged route between subsystems (API-first).
- Sensitive documents and signing keys in the innermost zone, never reachable from the edge.
- Infrastructure as code, with state and secrets kept inside the boundary.
- Stateless services, so a site can be rebuilt from code plus backups.
- Managed service when the Sovereign Cloud Solution offers it, otherwise self-host and record the choice.

## Review checklist

- Every component has a zone, an owner and at least one firewall rule.
- No rule is `any`/`any`; each has a reason.
- No component is a single point of failure, or the exception is recorded.
- Every outbound flow and every third-party dependency has a SEAL rating per Sovereignty Objective, and none is below the required minimum without a recorded mitigation.
- Encryption keys for state stores, backups and signing are held by us, not by the provider (SOV-3).
- Storage, processing, backups and DR stay inside the agreed jurisdiction with no fallback to a third country.
- Signing key custody and the restore path are described and testable.
- Each claim about the Sovereign Cloud Solution is verified or marked `(unverified)` with an open point.

## Do not

- Default to AWS, Azure or GCP services, or add a public SaaS dependency without a recorded reason.
- Claim a Sovereign Cloud Solution capability, certification, location or assurance level you have not seen in a source the user gave you. A marketing page is not evidence for a level.
- Edit an accepted decision record after the PoC phase; supersede it with a new one then (DR-0005).
- Weaken an invariant or contradict an existing architecture rule. Stop and ask.
- Put implementation detail (Terraform, Helm) in a documentation repository; it belongs in the service repositories.
