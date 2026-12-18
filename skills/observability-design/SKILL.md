---
name: observability-design
description: Use when a service, endpoint, job or integration is added or changed and nobody has said how anyone will know it works in production; when defining SLIs, SLOs, error budgets, alerts, dashboards, logs, metrics or traces; or when alerts are noisy, missing, or users noticed an outage first.
---

# Observability design

Sources: Google, *Site Reliability Engineering* (2016), "Service Level Objectives" and "Monitoring Distributed Systems"; *The Site Reliability Workbook* (2018), "Alerting on SLOs"; the OpenTelemetry documentation. Check the current versions before you cite them.

Observability is designed with the change, not added after an outage. Measure what users feel, alert only when someone must act, and make every failure mode in the design visible.

## Process

1. **List the critical journeys** from the spec: the requests and jobs whose failure users notice.
2. **Define SLIs** per journey, measured as close to the user as possible:

   | SLI | Measures |
   | --- | --- |
   | Availability | Good events divided by valid events |
   | Latency | Share of requests faster than a threshold, at a percentile |
   | Freshness | Age of the newest processed data, for jobs and pipelines |
   | Correctness | Share of results that pass a check, where one can be automated |

3. **Set SLOs:** a target and a window per SLI, agreed with the owner of the service. The error budget is what the target leaves.
4. **Design alerts:** page a person only on a fast burn of the error budget; a slow burn opens a ticket. Every alert has an owner and a runbook.
5. **Choose the telemetry:** metrics (rate, errors and duration per service; utilization, saturation and errors per resource), structured logs carrying a request or trace id, and traces across every process boundary.
6. **Map failure modes:** for each way the design can fail (a dependency down, a queue backing up, a job that never runs, a certificate expiring), name the signal that shows it. A failure mode with no signal is a gap.
7. **Draw one dashboard per journey:** the SLI against its SLO, the budget left, and the dependencies.

## Rules

- Alert on symptoms users feel, not on causes alone. High CPU with no user impact is a ticket, not a page.
- An alert with no action and no runbook is removed or turned into a ticket.
- A scheduled job has an alert for not having run, not only for having failed.
- Telemetry carries no secrets and no personal data beyond an allow-list of fields, and its retention follows the data classification.
- Keep label cardinality bounded: no user id or request id as a metric label.
- Which tests run in production belongs to `test-strategy`.

## Output

1. The SLI and SLO table per journey.
2. The alert table: condition, page or ticket, runbook, owner.
3. The telemetry per component.
4. The failure modes and the signal for each, with the gaps.
5. The dashboards.
