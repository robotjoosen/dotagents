---
name: spec-writing
description: "Use when writing or changing a feature spec before tickets or code: defining what must be true for a feature, writing acceptance criteria or Gherkin scenarios, designing an HTTP or event API, writing or reviewing an OpenAPI, AsyncAPI, or Arazzo document, or when a ticket or change has no spec or contract to link."
---

# Spec writing

In spec-driven development the spec is the source of truth. It is written before the tickets and the code. Tickets link it, code implements it, and tests prove it.

## Process

1. **Read first.** The domain glossary, accepted decisions, standards, the existing specs and contracts, and the code the feature touches. The spec uses glossary terms only. A question the code or docs answer is not open.
2. **Write the parts below** in `docs/specs/<feature>/`, with contracts in `docs/specs/contracts/`. Layout, front matter, criterion ids, and scenario tags follow `docs-levels` when the project uses it.
3. **Validate.** Run the project's contract validator or linter on every contract, and check every criterion has a scenario.
4. **Record what you cannot decide** as an open question, with the options and the default you would take. Do not guess it into the spec.
5. **Change the spec first.** A behavior change starts as a spec change. When code and spec disagree, decide which is wrong and fix the spec before the code.

## Parts of a spec

| Part | Notation | Passes when |
| --- | --- | --- |
| Purpose and scope | Prose | One paragraph, plus what is out of scope |
| Acceptance criteria | Numbered list (`AC1`) | Each is observable and testable by a test, a command, or a measurable artifact. "It works" is not a criterion. |
| Scenarios | Gherkin | Every criterion has a scenario; every error and boundary has one too, not only the happy path |
| API contract | OpenAPI (HTTP) or AsyncAPI (events) | See below |
| Multi-step API workflows | Arazzo | Each step names a contract operation |
| Data | Tables or examples | Every accepted value saves, reloads, and still validates (storage round trip) |
| State | Mermaid `stateDiagram-v2` | Every state and every transition, each labelled with its event and guard (`cancel [age < 24h]`); a request the state does not allow is named as rejected, with its status |
| Non-functional criteria | Numbers | Latency, throughput, and capacity as a percentile and a limit (`p95 < 300 ms at 200 requests/s`) |
| Settings | Table | Every value the feature reads from its environment (configuration variable, file path, working directory, schedule and its timezone, run-as user) has its value or default and who sets it |

## The contract comes first

An API is only specified when its contract document exists.

- For an HTTP or event API, the contract is written or updated before the tickets and the implementation.
- It covers every path or channel, method, parameter, status code (including errors), header, and schema the service answers, including unchanged paths and the generic not-found answer, not only the ones the work adds.
- A new contract uses the latest spec version the project's validator supports: OpenAPI 3.2 (3.2.1, September 2026) or AsyncAPI 3.1 (January 2026), else OpenAPI 3.1. Check these are still current at https://spec.openapis.org/oas/latest.html and https://www.asyncapi.com/docs/reference/specification/latest.
- Specs and tickets reference the contract. They do not restate payloads or schemas.
- A ticket whose API has no contract is not ready.

## From spec to tests

Every criterion maps to a scenario, and every scenario to a test with the same name. Every contract gets a contract test that loads the contract file. Which approach and stage each test uses belongs to `test-strategy`.

## Reply

List the spec and contract paths written or changed, the criteria with their scenarios, the validator command and result, and the open questions.
