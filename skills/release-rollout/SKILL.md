---
name: release-rollout
description: Use when planning or running how a verified change reaches production users: a staged or canary rollout, feature flags, blue-green or dark launch, a rollback plan or release checklist, or deciding whether to widen, pause or roll back a rollout in progress.
---

# Release rollout

Sources: Google, *The Site Reliability Workbook* (2018), "Canarying Releases"; Pete Hodgson, "Feature Toggles (aka Feature Flags)" (martinfowler.com, 2017). Check the current editions before you cite them.

A rollout moves a verified change to users in stages, each with a threshold that must hold before the next, and a rollback that is known before it starts.

## Process

1. **Scope.** List what changes: code at which SHAs, configuration, flags, schema and stored data, and dependencies. List separately what cannot be undone: data written in a new format, messages sent, a contracted schema.
2. **Pick the strategy** per part:

   | Strategy | Fits |
   | --- | --- |
   | Feature flag | Code that can ship dark; exposure by share or cohort; a fast switch-off |
   | Canary | A new build on a small share of instances, compared with the rest |
   | Blue-green | Two full environments and a switch; a fast, whole rollback |
   | All at once | Low risk, fast rollback, and nothing a canary would show |

3. **Write the stages:** a table of stage, audience or share, minimum duration or sample, the signals and the thresholds that must hold (the SLOs from `observability-design`), who decides to widen, and the rollback action.
4. **Write the rollback** per stage: the exact command or flag change, how long it takes, and what it does not undo. A part with no rollback gets a roll-forward plan, and the human approves it before the rollout starts.
5. **Pre-flight:** the SHAs match the verified ones, the expand step of any data migration is done, alerts are on, the person on call knows, and anyone who must hear about it has been told.
6. **Run.** Widen only when a stage's thresholds hold for its whole duration. On a breach, roll back first and investigate after; when users were affected, follow `incident-response`.
7. **Close.** Record what was released, when, and by whom. A flag left in place gets an owner and a removal date.

## Rules

- A rollout changes shared state. The human approves the plan before the first stage; an agent never starts one on its own.
- Thresholds are written before the rollout starts. "Looks fine" is not a threshold.
- Separate deploying from releasing where you can: ship dark behind a flag, then expose.
- A schema change ships in expand-then-contract steps: the expand step before the code that needs it, the contract step after every reader has moved.
- Which tests run at the canary stage belongs to `test-strategy`.
- Respect freeze periods. A rollout that would cross one waits.

## Output

1. The rollout plan: scope, what cannot be undone, strategy, the stages table, rollback per stage, and the pre-flight list.
2. After the rollout: the release record and any open flag with its owner and removal date.
