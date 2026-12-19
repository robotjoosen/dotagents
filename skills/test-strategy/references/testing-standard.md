# Writing the testing standard

The standard is written by interviewing the human with multiple-choice questions. The agent proposes; the human chooses. Every approach in `approaches.md` ends in the standard as required, optional, or ruled out: none is left out silently.

## Before asking

Read the project's specs, contracts, architecture decisions, the existing standard, and the code's current test setup (frameworks, CI jobs, containers, fakes). Build each question's options from what was found. Ask nothing the evidence already settles: write it as a rule with its evidence, and list it in the final review instead. Evidence settles only what the project already does or has decided: a tool it installs, a command a CI job runs, an accepted decision. It never settles what the project should do: a contract, a latency criterion, or a skill default is a reason to recommend an option, not a rule. Whether a check blocks a merge is settled only by what CI enforces today.

## Interview

1. **Approaches, by group.** Ask one multi-select question per group below: "Which are required?" Each option says when it would apply here and what it costs; recommended options come first, marked, with the evidence or default behind them. Drop an approach the evidence settles; drop a group left empty.
2. **Ruled out.** Then offer the approaches not chosen as required, at most four per question, those the evidence argues against first: "Which are ruled out?" The rest are optional. Each option states the reason to rule it out; choosing it takes that reason. A ruled-out approach whose reason the human did not see or give gets one follow-up question for the reason.
3. **The other sections**, in the template's order: tools, dependencies, commands, gates, plans. Single choice where one answer holds (real or fake per dependency), multi-select where choices combine (gates). Tools: one question per required approach that needs a tool not settled by the evidence, one tool per option, so no required approach is left without a tool and the human can mix tools freely; approaches that share a tool (pytest for unit and integration) share a question.
4. **Rounds.** Up to four questions per round, in this order. A round holds one section only (approach groups count as one section, ruled out as another): a round that ends a section stops there, even with fewer than four questions, and says which section comes next.
5. Each question names the decision and why it matters for this project, with two to four options. Never merge groups or sections into one question to save rounds: a question with more than four options is split. The human can always answer in their own words.
6. An answer that conflicts with an earlier answer or an accepted decision is put back to the human as a new question naming both. Do not resolve it yourself.
7. A question the human skips or cannot answer becomes an open question in the docs, with the recommended option as its proposed answer. It is not written as a rule.

When the questions cannot be put to the human now, record each in the docs as an open question with its options and the recommended one, and write no rule for it.

### Groups

| Stage | Group | Approaches |
| --- | --- | --- |
| Pre-production | Scope | Unit, functional, component, integration |
| Pre-production | Interfaces and acceptance | Contract, acceptance, regression, end-to-end |
| Pre-production | Input and correctness | Property-based, fuzz, formal verification, mutation |
| Pre-production | Code quality and speed | Static analysis and lint, coverage, benchmark, performance |
| Pre-production | Build and people | Smoke, usability and UI/UX, security (penetration, threat modeling) |
| Deploy | Environment | Integration in the environment, config |
| Deploy | Traffic | Load, soak, shadowing, tap compare |
| Release | Exposure | Canarying, feature flagging, traffic shaping |
| Release | Signals | Monitoring, exception tracking |
| Post-release | Observe | Logs, events, tracing; monitoring and real user monitoring; profiling |
| Post-release | Experiment | Chaos testing, teeing, A/B tests, dynamic exploration |
| Post-release | Operate | Auditing, on-call experience |

## Writing

Write it where the docs level puts standards, with `status: proposed` where the level has a status. Every rule names the check that enforces it (a CI job, a command), or says it has none yet. Then show the human the draft, with the rules taken from evidence listed separately, and ask whether to accept it. Only the human's answer accepts it. Record the acceptance with the human's words: in the status line where the level has one, otherwise in the commit message of the accepted standard.

```text
## Required approaches     approach, when it applies (trigger), stage, blocking in CI: yes | no
## Optional                approach
## Ruled out               approach, reason
## Tools                   approach, framework or tool, version policy
## Dependencies            dependency, real (how it runs in tests) | fake (which, who tests the fake)
## Commands                suite, command, where it runs (local, CI job, pipeline stage)
## Gates                   what blocks a merge, a deploy, a release
## Plans                   where per-change test plans are kept
```
