---
name: cloud-platform-design
description: Use when designing or reviewing architecture on AWS, Azure, Google Cloud, a sovereign cloud, hybrid, multi-cloud, or on-prem, when the platform choice itself is open, or when a design leans on a vendor service or a multi-cloud claim.
---

# Cloud platform design

Use the platform's own vocabulary and its well-architected guidance, and check current service names, limits, regions, and pricing before relying on them. They change. Cite what you read; mark the rest `(from memory, verify)`.

| Context | Frame the design with | Watch for |
| --- | --- | --- |
| AWS | AWS Well-Architected Framework (six pillars), multi-account landing zone (Organizations, Control Tower, SCPs), IAM and KMS boundaries | Region and account blast radius, service quotas, egress and cross-AZ cost, proprietary service lock-in |
| Azure | Azure Well-Architected Framework, Cloud Adoption Framework landing zones, management groups, Entra ID, Azure Policy, Key Vault | Subscription and tenant boundaries, Entra dependency, regional capacity, licensing interplay |
| Google Cloud | Google Cloud Well-Architected Framework (formerly Architecture Framework), organization and folder hierarchy, VPC Service Controls, IAM and Cloud KMS | Project boundaries, org policies, regional service gaps, proprietary data services |
| Sovereign cloud | The European Commission's Cloud Sovereignty Framework (v1.2.1, October 2025, eight objectives scored against minimum SEAL levels 0 to 4; check for a newer version), plus the provider's own sovereign offering or an EU provider, and applicable EU law (GDPR, NIS2, DORA, Data Act, AI Act where relevant) | Jurisdiction of the operator and parent company, key custody, support access paths, control-plane and telemetry location, non-EU dependencies |
| Hybrid, multi-cloud, on-prem | Portable abstractions only where the exit value justifies the cost; CNCF and open standards (Kubernetes, OpenTelemetry, OCI, Terraform or OpenTofu) | Lowest-common-denominator trap, double operations cost, inconsistent identity and policy |
| Not chosen yet | The logical architecture first (components, data flows, trust boundaries, quality targets), then one mapping per candidate platform | A vendor default slipping in before the requirements pick one |
| Another named platform | That provider's own architecture and landing-zone guidance; ask the user if you find none | Substituting one of the vendors above |

## Rules

- Never recommend a vendor service for its own sake. Say what it gives, what it costs, and how you would leave.
- Prefer open standards and portable interfaces where the exit value is real; accept proprietary services where the value exceeds the exit cost, and record that as a decision.
- A multi-cloud design needs a stated reason (regulation, resilience, bargaining, locality). "Avoid lock-in" alone is not enough.
- When the platform is unspecified, design the logical architecture first, then map it per platform.
- Where the platform is AWS, Azure, or Google Cloud and sovereignty matters, evaluate the provider's current sovereign or EU-specific offering as a distinct option, and verify its claims from provider documentation, not from marketing.

## Output

1. The requirements that drive the choice, with the quality targets.
2. The options compared against them: per platform or per service, what it gives, what it costs, and how you would leave.
3. One ADR draft per real choice (platform or managed service), with the alternatives and the exit path.
4. Unverified claims, each marked `(from memory, verify)`.
