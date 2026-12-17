---
name: api-contract-testing
description: Contract-first rules for HTTP and event APIs - the OpenAPI or AsyncAPI document comes before the code, a functional test loads it and validates real requests and responses, mutation proves the test, and stubs are as strict as the real contract. Use when designing, hardening, building, testing, verifying, or reviewing any ticket that creates or changes an API, or when building on a stub of an unlanded API.
---

# API contract testing

An API is only specified when a contract document exists, and the contract is only real when a test uses it.

## The contract comes first

- For an HTTP or event API, the contract is an OpenAPI or AsyncAPI document in `docs/specs/contracts/`. It is written or updated before implementation starts.
- The contract covers every path, method, parameter, status code (including errors), header, and schema.
- Specs and tickets reference the contract. They do not restate it.
- A ticket whose API has no contract is not hardened.

## The contract test

- A functional test loads the contract document and validates real responses (status, headers, body schema) and real requests against it, including error responses.
- A hand-written copy of the schema inside a test does not count. A contract test that reads no contract file is a failed verdict.
- Prove the test: mutate the contract or a response (rename a field, change a status, drop a required property) and confirm the test fails.
- Check coverage in both directions: every route, method, and status the code serves is in the contract, and every contract path is served.

## Stubs of an unlanded API

- Building on a stub is a recorded decision per ticket, not a default. Small stubs (one page versus many) are cheap. Stubs that carry a whole contract (partial updates, concurrency control) make the fake the oracle.
- The decision also creates the re-verify ticket that runs the e2e unstubbed after the dependency lands, with an owner and a `DEPENDS ON`. It is not left as a follow-up.
- A stub is as strict as the real contract from its first commit: it rejects what the real server rejects (missing targets, forbidden operations, wrong content types). The stub has its own tests.
- The builder lists every difference between the stub and the real API in its report.
- Those differences (missing headers, unsupported methods or content types, paging limits) are contract gaps. Record them against the contract or as open questions, and mark the spec unverified against the real stack until the re-verify ticket passes.

## By activity

| Activity | What to do |
| --- | --- |
| Designing | Design the seam and list what the contract must cover |
| Hardening a ticket | Write or update the contract and link it in the spec; put the contract test in the acceptance criteria; block the ticket until both exist |
| Building | Implement against the contract and write the contract test |
| Testing | Mutate the contract and responses to prove the test fails |
| Reviewing or verifying | Check the contract exists, covers what the code serves, and the test fails under mutation |
