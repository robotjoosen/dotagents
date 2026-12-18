# Load testing

A load test turns a latency, throughput, or capacity criterion into numbers someone else can reproduce.

## Before the run

- Take the target from the criterion: a percentile and a limit (`p95 < 300 ms at 200 requests/s`), a throughput, or a number of concurrent users. A criterion without a number is not testable: send it back to the ticket.
- Run against a production-like build and environment: the real container, the real database with realistic data volume, no debug mode. Never against production or a shared environment without the owner's permission.
- Use the load tool the project already has. Otherwise pick a scriptable one (k6, Locust, Gatling, or `oha` for one endpoint) and check it is still maintained.
- Write the workload as a script in the repository: endpoints and their mix, payloads, ramp-up, steady-state duration, think time.

## The run

- Warm up first and leave the warm-up out of the numbers.
- Hold steady state long enough to see drift (at least a few minutes), and run at least 3 times.
- Record p50, p95, p99, maximum, throughput, error rate, and the resource use of the system under test (CPU, memory, connections).
- Watch the load generator too: if it saturates first, the result measures the generator.

## Evidence

Report the exact command, the workload script path, the build or SHA, the environment, and the numbers of every run against the criterion. A result that differs a lot between runs is a finding: find the cause before calling the criterion met.
