# Cloud Sovereignty Framework

Source: Cloud Sovereignty Framework, version 1.2.1, October 2025, European Commission, Directorate-General for Digital Services.
URL: <https://commission.europa.eu/document/download/09579818-64a6-4dd5-9577-446ab6219113_en?filename=Cloud-Sovereignty-Framework.pdf>
Original: `Cloud-Sovereignty-Framework-v1.2.1.pdf` in this folder. The PDF is authoritative; this file is a working copy of its tables.

The framework scores cloud providers in a tender. Here it is the scale for rating the dependencies of a design. A rating is our assessment, not an audit result.

## How the framework works

- A provider is assessed per Sovereignty Objective and gets a Sovereignty Effectiveness Assurance Level (SEAL) for each.
- The tender sets a minimum SEAL per objective. A provider that does not reach the minimum consistently across all objectives is rejected.
- All contributing factors of an objective are weighed together. A material weakness in one factor lowers the level for the whole objective.
- A Sovereignty Score, computed from the same questions, ranks the providers that pass. It is not a substitute for the SEAL assessment.
- Basis: CIGREF Trusted Cloud Referential v2, Gaia-X policy rules and architecture, the European Cybersecurity Certification Framework (ENISA, NIS2, DORA), and national schemes (France "Cloud de Confiance", Germany "Souveräner Cloud").

## Sovereignty Objectives

| Objective | Name                                  | Description                                                                                                                                                                                                              |
|-----------|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SOV-1     | Strategic Sovereignty                 | How far the services of a provider are anchored in the EU legal, financial and industrial ecosystem: ownership stability, governance influence, alignment with EU strategic priorities.                                  |
| SOV-2     | Legal & Jurisdictional Sovereignty    | The legal environment, exposure to foreign authority and enforceability of rights that govern the services: how far they are anchored in European jurisdiction and insulated from external legal claims.                  |
| SOV-3     | Data & AI Sovereignty                 | Protection, control and independence of data assets and AI services within the EU: how data is secured, where it is processed, and the autonomy customers keep over AI capabilities.                                    |
| SOV-4     | Operational Sovereignty               | The practical ability of EU actors to run, support and evolve a technology independently of foreign control: continuity of operations, skill availability, resilience against external dependencies.                    |
| SOV-5     | Supply Chain Sovereignty              | Geographic origin, transparency and resilience of the technology supply chain: how far critical components and processes stay under EU control or are exposed to non-EU dependencies.                                    |
| SOV-6     | Technology Sovereignty                | Openness, transparency and independence of the technology stack, so that EU actors can interoperate, audit and evolve solutions without lock-in to foreign proprietary systems.                                          |
| SOV-7     | Security & Compliance Sovereignty     | How far security operations, compliance obligations and resilience measures are controlled within the EU: independence from foreign jurisdictions and long-term operational assurance.                                   |
| SOV-8     | Environmental Sustainability          | Autonomy and resilience of cloud services over the long term in relation to energy usage, dependency and raw material scarcity.                                                                                          |

## Contributing factors

### SOV-1 Strategic

- Bodies with decisive authority over the services are located within EU jurisdiction.
- Assurances against change of control.
- Degree to which the provider relies on financing from EU sources.
- Extent of investment, jobs and value creation within the EU.
- Involvement in EU initiatives; consistency with digital, green and industrial sovereignty objectives defined at EU level.
- Ability to sustain secure operations against requests to cease or suspend the service, or if vendor support is withdrawn or disrupted.

### SOV-2 Legal & Jurisdictional

- The national legal system governing the provider's operations and contracts.
- Degree of exposure to non-EU laws with cross-border reach (for example the US CLOUD Act, the Chinese Cybersecurity Law).
- Legal, contractual or technical channels through which non-EU authorities could compel access to data or systems.
- Applicability of international regimes that may restrict usage or transfer.
- Location of intellectual property creation, registration and development (EU versus third countries), and the legal jurisdiction where it is created and developed.

### SOV-3 Data & AI

- Only the customer, not the provider, has effective control over cryptographic access to their data.
- Visibility into when, where and by whom data is accessed, including auditability of AI model usage, and mechanisms guaranteeing irreversible removal of data with verifiable evidence.
- Strict confinement of storage and processing to European jurisdictions, with no fallback to third countries.
- Extent to which AI models and data pipelines are developed, trained, hosted and governed under EU control, minimising dependency on non-EU technology stacks.

### SOV-4 Operational

- Ease of migrating workloads or integrating with alternative EU-controlled solutions without vendor lock-in.
- Capacity for EU operators to manage, maintain and support the technology without non-EU vendor involvement.
- An EU-based talent pool with the expertise to operate and sustain the service.
- Operational support delivered from within the EU and subject exclusively to EU legal frameworks.
- Availability of full technical documentation, source code and operational know-how enabling long-term autonomy.
- Location and legal control of critical suppliers or subcontractors involved in service delivery.

### SOV-5 Supply Chain

- Geographic source of key physical parts; countries where hardware is manufactured or assembled.
- Jurisdiction and provenance of embedded code controlling hardware (firmware).
- Origin of software: where and by whom it is architected and programmed; location and jurisdiction governing packaging, distribution and updates.
- Degree of reliance on non-EU vendors, facilities or proprietary technologies.
- Visibility into the entire supplier and sub-supplier chain, including audit rights.

### SOV-6 Technology

- Integration through well-documented, non-proprietary APIs or protocols; adherence to publicly governed, widely adopted standards, reducing dependency on single vendors.
- Software available under open licences, with rights to audit, modify and redistribute.
- Visibility into the design and functioning of the service: architectural documentation, data flows, dependencies.
- Degree of EU independence in high-performance computing, including processors, accelerators and software ecosystems.

### SOV-7 Security & Compliance

- EU and internationally recognised certifications (for example ISO, ENISA schemes).
- Adherence to GDPR, NIS2, DORA and other EU frameworks.
- Security operations centres and response teams operating exclusively under EU jurisdiction; control over security monitoring and logging, with the customer or an EU authority able to oversee logs, alerts and monitoring directly.
- Transparent, timely and EU-compliant reporting of breaches and vulnerabilities; maintenance autonomy: ability to develop, test and apply security patches independently of non-EU vendors.
- Capacity for EU entities to perform independent security and compliance audits with full access.

### SOV-8 Environmental Sustainability

- Energy-efficient infrastructure (for example low PUE) and measurable improvement targets.
- Circular economy practices: reuse, refurbishment and responsible end-of-life treatment of hardware.
- Transparent measurement and disclosure of carbon emissions, water usage and other sustainability indicators.
- Renewable or low-carbon energy to power infrastructure and operations.

## Sovereignty Effectiveness Assurance Levels

| Level  | Name                     | Meaning                                                                                                                                                              |
|--------|--------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SEAL-0 | No Sovereignty           | Service, technology or operations under exclusive control of non-EU third parties, governed entirely in non-EU jurisdictions.                                        |
| SEAL-1 | Jurisdictional           | EU law formally applies with limited practical enforceability; service, technology or operations under exclusive control of non-EU third parties.                    |
| SEAL-2 | Data Sovereignty         | EU law applicable and enforceable, with material non-EU dependencies remaining; service, technology or operations under indirect control of non-EU third parties.    |
| SEAL-3 | Digital Resilience       | EU law applicable and enforceable, EU actors exercising meaningful but not full influence; service, technology or operations under marginal control of non-EU parties. |
| SEAL-4 | Full Digital Sovereignty | Technology and operations under complete EU control, subject only to EU law, with no critical non-EU dependencies.                                                   |

## Sovereignty Score

Weights per objective:

| Objective | Weight |
|-----------|--------|
| SOV-1     | 15%    |
| SOV-2     | 10%    |
| SOV-3     | 10%    |
| SOV-4     | 15%    |
| SOV-5     | 20%    |
| SOV-6     | 15%    |
| SOV-7     | 10%    |
| SOV-8     | 5%     |
| Total     | 100%   |

Sovereignty Score = sum over n = 1..8 of ( Score(SOVn) / Max. Score(SOVn) ) × Weight(SOVn) %

The weights reflect that a procurement procedure already contains significant safeguards for SOV-2 and SOV-7.

## Rating template for a design

| Dependency      | SOV-1                    | SOV-2 | SOV-3 | SOV-4 | SOV-5 | SOV-6 | SOV-7 | SOV-8 | Evidence |
|-----------------|--------------------------|-------|-------|-------|-------|-------|-------|-------|----------|
| dependency name | SEAL-n or `(unverified)` |       |       |       |       |       |       |       | source   |

Rules when rating:

- A rating without evidence is `(unverified)`.
- A provider's marketing page is not evidence for a level.
- A material weakness in one contributing factor lowers the level of the objective.
