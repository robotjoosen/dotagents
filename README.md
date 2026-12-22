# dotagents

My agent skills, for Claude Code, Codex, OpenCode, Gemini CLI, Copilot CLI and Cursor.

## Install

```sh
curl -fsSL https://raw.githubusercontent.com/robotjoosen/dotagents/main/install.sh | sh
```

It clones this repo to `~/.local/share/dotagents`, and asks which agents to install for. Claude Code gets the skills as the `rjstack` plugin, so each one is named `rjstack:<skill>`, for example `/rjstack:ticket-writing`. The other agents get a link per skill, without the prefix. Safe to rerun.

For Claude Code alone, this is enough:

```sh
claude plugin marketplace add robotjoosen/dotagents
claude plugin install rjstack@dotagents
```

## Uninstall

```sh
curl -fsSL https://raw.githubusercontent.com/robotjoosen/dotagents/main/uninstall.sh | sh
```

See [repository.md](repository.md) for what each file is.
