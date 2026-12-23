---
name: language-standards
description: Use when writing, designing, or reviewing code in Go, Python, PHP, TypeScript, or another language, or when choosing which formatter, linter, and type checker to run.
---

# Language standards

Write code the way the language's community writes it, and follow the published standard for it. The repo's own conventions win when they are stricter or explicit.

Detect the languages in the repo and apply the matching standard. Run the formatter, linter, and type checker the standard implies, and report their output.

| Language | Standard | Check with |
| --- | --- | --- |
| Go | The 100 Go Mistakes and How to Avoid Them (https://100go.co/), Effective Go, Go Code Review Comments. Handle every error and wrap with `%w`. Avoid goroutine leaks, shadowed variables, and misused `init`, interface pollution, and premature optimization. Accept interfaces, return structs. Pass `context.Context` first. Use table-driven tests. | `gofmt`, `go vet`, `staticcheck` or `golangci-lint`, `go test -race ./...` |
| Python | PEP 8 (style), PEP 257 (docstrings), PEP 484 and successors (type hints), PEP 20 (idioms). | `ruff` or `flake8`, `black` or `ruff format`, `mypy` or `pyright`, `pytest` |
| PHP | PSR-1, PSR-12 (or PER Coding Style, its successor), PSR-4 (autoloading), plus PSR-3, PSR-7, PSR-11, PSR-15 where the project uses those interfaces. Use `declare(strict_types=1)` and typed properties. | `phpcs` or `php-cs-fixer`, `phpstan` or `psalm`, `phpunit` |
| TypeScript | `strict` mode, explicit module boundaries, the repo's ESLint config. | `tsc --noEmit`, ESLint, the repo's test runner |
| Other | The language's official style guide and community idioms (for example Rust API Guidelines and `clippy`). | The ecosystem's formatter, linter, and type checker |

## Structural idioms

Design in the language's own idiom; do not import a Java shape into a language that does not need it.

- **Go:** packages by capability, small consumer-side interfaces, explicit error returns.
- **Python:** modules with type hints and clear package boundaries.
- **PHP:** PSR-4 autoloading and PSR interfaces where the project uses them.
- **TypeScript:** strict mode and explicit module boundaries.

Where the repo has a convention, follow it unless it is the problem, and then say so.

## Comments

Code carries no comments. When one disagrees with the code, the code is what runs: never read, explain or change code on the word of a comment.

- **The language's standard overrules this** where it asks for documentation: Python docstrings on public names (PEP 257), Go doc comments on packages and exported names. The repo's own linter config counts too.
- Also allowed: what a tool reads (`//go:embed`, `# noqa`, `@ts-expect-error`, PHPDoc types) and licence headers.
- Documentation says what a caller needs. It never explains the body, tells history, or holds a rule that the code does not enforce.
- "But this one explains why": a why goes in a name, a test, an ADR or the commit message. A TODO is a ticket.
- Changing code under a comment: remove the comment, or correct it when the standard asks for it. Leave comments elsewhere alone.

Run it on every change, and fix each line it prints:

```sh
python3 <this skill>/scripts/check_comments.py --base <branch the change starts from>
```

It checks added lines in Python, Go, PHP, JavaScript and TypeScript. A comment the repo's convention requires is let through with `--allow <regex>`, naming that convention in the report. For another language, read the diff.

## Rules

- Use the version of the standard the project already targets (Go version in `go.mod`, Python and PHP version in the config). If unsure, check; do not assume.
- Do not reformat code you did not change. Keep the diff inside scope.
- A deliberate deviation from a standard is stated in the report with the reason.
- A standard you cannot run a check for is reported as unchecked.
