---
name: spec-writing
description: "Use when writing or changing a feature spec before tickets or code: acceptance criteria, Gherkin scenarios, HTTP or event API design, or writing an OpenAPI, AsyncAPI, or Arazzo document (no tests)."
---

# Spec writing

In spec-driven development the spec is the source of truth. It is written before the tickets and the code. Tickets link it, code implements it, and tests prove it.

## Process

1. **Read first.** The domain glossary, accepted decisions, standards, the existing specs and contracts, and the code the feature touches. The spec uses glossary terms only. A question the code or docs answer is not open.
2. **Write the parts below** in `docs/specs/<feature>/spec.md`, Gherkin in a `gherkin` block there or in `scenarios.feature` beside it, contracts in `docs/specs/contracts/`. Criteria follow [Criterion format](#criterion-format), and one that serves a business requirement cites it (`ORDER-001 (BR2): ...`); invariants are `INV1`, ...; each scenario is tagged with the criteria it covers (`@ORDER-001`), and scenario names are unique within the feature. Front matter follows `docs/README.md`.
3. **Validate** from the project root, and fix every error:

   ```sh
   python3 <this skill>/scripts/check_spec.py docs --contract-cmd "<the project's contract validator> {}" [--tests <test dir>]
   ```

   It checks ids, `Check:` lines, tags, that every criterion of type `test` has a scenario, links, and every contract through the validator. With `--tests`, once tests exist, every scenario name and every `INV` id must appear in a test. A level 1 project's specs under `## Specs` in `docs/README.md` are checked too. `--selftest` tests the script.
4. **Record what you cannot decide** as an open question, with the options and the default you would take. Do not guess it into the spec.
5. **Change the spec first.** A behavior change starts as a spec change. When code and spec disagree, decide which is wrong and fix the spec before the code.

## Parts of a spec

| Part | Notation | Passes when |
| --- | --- | --- |
| Purpose and scope | Prose | One paragraph, plus what is out of scope |
| Acceptance criteria | List with ids and checks (`ORDER-001`) | Each is observable and testable by a test, a command, or a measurable artifact. "It works" is not a criterion. |
| Scenarios | Gherkin | Every criterion of type `test` has a scenario; every error and boundary has one too, not only the happy path |
| Invariants | Numbered list (`INV1`) | What must hold for every input and every order of events ("a refund never exceeds the order total"), each naming how it is checked: a property-based test, or a model check for concurrent or multi-step flows |
| API contract | OpenAPI (HTTP) or AsyncAPI (events) | See below |
| Multi-step API workflows | Arazzo | Each step names a contract operation |
| Data | Tables or examples | Every accepted value saves, reloads, and still validates (storage round trip) |
| State | Mermaid `stateDiagram-v2` | Every state and every transition, each labelled with its event and guard (`cancel [age < 24h]`); a request the state does not allow is named as rejected, with its status |
| Non-functional criteria | Numbers | Latency, throughput, and capacity as a percentile and a limit (`p95 < 300 ms at 200 requests/s`) |
| Settings | Table | Every value the feature reads from its environment (configuration variable, file path, working directory, schedule and its timezone, run-as user) has its value or default and who sets it |

## Criterion format

```markdown
- ORDER-001 (BR2): A duplicate order is rejected.
  Check: test `pytest tests/test_import.py::test_duplicate_order`
- ORDER-002: The order list looks like the approved design.
  Check: sign-off: the owner compares the page with the design
```

- The id is a key for the feature and three digits. It is unique across all specs, and it is never reused for another criterion.
- `Check:` holds the type and the one command that proves the criterion: `test`, `property`, `contract`, `schema`, `budget`, or `scan`. Exit 0 means proven, and the same commit always gives the same result.
- `sign-off` is for what no command can judge, such as look and tone. It says who judges what. A criterion that is only vague is rewritten instead.
- The command fails when its test does not exist. Many runners pass when a name filter matches nothing (`go test -run` does), so see the command fail without the feature before you trust it.
- An older spec may keep `AC1` ids, without `Check:` lines, until a ticket builds on it. fettle refuses such a ticket, so convert the spec first. Do not mix the two forms in one spec.

## The contract comes first

An API is only specified when its contract document exists.

- For an HTTP or event API, the contract is written or updated before the tickets and the implementation.
- It covers every path or channel, method, parameter, status code (including errors), header, and schema the service answers, including unchanged paths and the generic not-found answer, not only the ones the work adds.
- A new contract uses the latest spec version the project's validator supports: OpenAPI 3.2 (3.2.1, September 2026) or AsyncAPI 3.1 (January 2026), else OpenAPI 3.1. Check these are still current at https://spec.openapis.org/oas/latest.html and https://www.asyncapi.com/docs/reference/specification/latest.
- Specs and tickets reference the contract. They do not restate payloads or schemas.
- A ticket whose API has no contract is not ready.

## From spec to tests

Every criterion of type `test` maps to a scenario, and every scenario to a test with the same name. Every invariant maps to a property-based test or a model check that names its `INV` id. Every contract gets a contract test that loads the contract file. A scenario proven by driving the running app (a browser, the CLI, the device) still gets a script with the scenario's name, and its screenshot, recording, or output is the evidence the verifier attaches. Which approach and stage each test uses is out of scope.

## Reply

List the spec and contract paths written or changed, the criteria with their scenarios, the invariants, the `check_spec.py` command and its last line, and the open questions.
