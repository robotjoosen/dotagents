# Test approaches by stage

Testing does not stop at merge. Each stage catches failures the earlier ones cannot see. The four stages follow Cindy Sridharan, "Testing in Production, the safe way" (2018).

## Pre-production: before the change ships

| Approach | Use when | Rule |
| --- | --- | --- |
| Unit | Logic, branches, calculations | Test through the public interface; never mock the code under test |
| Functional | A feature's behavior as its caller sees it | One test per acceptance criterion |
| Component | A service or UI component alone, its dependencies faked | Fakes as strict as the real dependency |
| Integration | Code meets a database, queue, file system, or other process | Use the real dependency (a container), not a mock |
| Contract | An HTTP or event API between parts or teams | `contract-testing.md` |
| Property-based | Invariants over a large input space: round trips, parsers, sorting, money | State the invariant; keep the shrunk failing case as a regression test |
| Fuzz | Parsers, decoders, anything that reads untrusted input | Run in CI with a time budget; keep the crashing inputs as a corpus |
| Formal verification | Concurrency protocols, consensus, money movement, where a bug is very costly | Model the design (TLA+, Alloy), not the code; only where the cost is justified |
| Static analysis and lint | Every change | Run in CI and block the merge; never silence a rule without a reason in the code |
| Mutation | Checking that the tests catch a regression | Not planned per change unless the testing standard requires it |
| Coverage | Finding untested code | A gap finder, not a target: covered lines can still have no assertion |
| Benchmark | A hot path or an explicit performance criterion | Compare against the previous SHA on the same machine; several runs |
| Acceptance | The ticket's acceptance criteria | Each criterion maps to a named test or command |
| Regression | A bug fix | The test fails before the fix and passes after |
| Smoke | Every build | A few checks that the build starts and its main path answers |
| End-to-end | The main user journeys across the stack | Few; a journey only e2e protects is not protected while e2e is skipped in CI |
| Usability and UI/UX | New or changed screens | Watch a real user do a task; check accessibility and worst-case data (`break-ui`) |
| Security: penetration and threat modeling | New trust boundary, auth, personal data, or public endpoint | Threat model at design time; probe the running build before release |
| Performance | Latency, throughput, or capacity criterion | See load and soak tests below |

## Deploy: the build in its real environment, before users reach it

| Approach | Use when | Rule |
| --- | --- | --- |
| Integration in the environment | Every deploy | Run against the deployed services, not local fakes |
| Tap compare | Replacing or rewriting a service | Send the same requests to old and new; diff the responses |
| Load | A latency, throughput, or capacity criterion | `load-testing.md` |
| Shadowing | A risky backend change | Mirror real traffic to the new version; discard its responses and writes |
| Config | Every config or infrastructure change | Validate config against its schema and start the service with it before rollout |
| Soak | Leaks, slow drift, connection exhaustion | Hold realistic load for hours; watch memory, handles, and latency over time |

## Release: exposing the change to users

| Approach | Use when | Rule |
| --- | --- | --- |
| Canarying | Every release that can be staged | Small share first; compare its error rate and latency to the baseline; roll back on a threshold, automatically where possible |
| Monitoring | Every release | Dashboards and alerts on the signals the change affects exist before the release |
| Traffic shaping | Moving users between versions or regions | Shift in steps with a rollback at each step |
| Feature flagging | Code that ships before it is ready, or must be switched off fast | Test both flag states; remove the flag once rollout ends |
| Exception tracking | Every release | New exception types after the release are triaged before widening the rollout |

## Post-release: learning from production

| Approach | Use when | Rule |
| --- | --- | --- |
| Teeing | Validating a new data path | Copy production input to the new path and compare its output offline |
| Profiling | A performance complaint or regression | Profile production (continuous profiler) before optimizing |
| Logs, events, tracing | Every service | Structured, correlated by request ID; no personal data |
| Chaos testing | Claims of resilience: failover, retries, timeouts | Hypothesis first, small blast radius, an abort switch, and the owner's permission |
| Monitoring and real user monitoring | Every user-facing service | Alert on what users feel (latency, errors), measured from the client too |
| A/B tests | A product decision between variants | Decide the metric and sample size before starting |
| Dynamic exploration | Unknown behavior in production | Query traces and events ad hoc to answer a question no dashboard covers |
| Auditing | Access to data, money, or permissions | Record who did what; check the audit trail in a test |
| On-call experience | Every service with alerts | Each alert has a runbook and an action; review pages after each incident |
