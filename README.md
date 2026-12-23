# dotagents

My agent skills, for Claude Code, Codex, OpenCode, Gemini CLI, Copilot CLI and Cursor.

## Install

```sh
curl -fsSL https://raw.githubusercontent.com/robotjoosen/dotagents/main/install.sh | sh
```

It clones this repo to `~/.local/share/dotagents`, and asks which agents to install for. Claude Code gets the skills as the `rjstack` plugin, so each one is named `rjstack:<skill>`, for example `/rjstack:ticket-writing`. The other agents get a link per skill, without the prefix. Rerun it to update.

For Claude Code alone, this is enough to install:

```sh
claude plugin marketplace add robotjoosen/dotagents
claude plugin install rjstack@dotagents
```

Claude Code 2.1.357 cannot update a plugin installed this way, because this repo uses SHA-256 commit ids. To update, run the script above: it switches the plugin to the clone.

## Work mode

`/rjstack:work-mode <what you want>` takes a task from request to proven result: it picks a playbook, runs the skills that playbook names, and reads a principle only when one applies. It starts only when you ask for it. New behavior is built only from a ticket you accepted; tickets live in files, GitHub issues or Jira. Every other skill also works on its own.

Two modes cover half of that road each, with the same rules:

- `/rjstack:discovery-mode <idea>` ends with tickets for you to accept, and the documents they stand on. It writes no product code.
- `/rjstack:build-mode <ticket or bug>` ends with verified work on a branch.

## Uninstall

```sh
curl -fsSL https://raw.githubusercontent.com/robotjoosen/dotagents/main/uninstall.sh | sh
```

See [repository.md](repository.md) for what each file is.
