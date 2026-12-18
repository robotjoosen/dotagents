# Sourced from the clone by install.sh and uninstall.sh; do not run it.

# name|home folder|user-level skills folder
agents() {
  printf '%s\n' \
    "Claude Code|$HOME/.claude|$HOME/.claude/skills" \
    "Codex|$HOME/.codex|$HOME/.codex/skills" \
    "OpenCode|$HOME/.config/opencode|$HOME/.config/opencode/skills" \
    "Gemini CLI|$HOME/.gemini|$HOME/.gemini/skills" \
    "Copilot CLI|$HOME/.copilot|$HOME/.copilot/skills" \
    "Cursor|$HOME/.cursor|$HOME/.cursor/skills"
}

# My skills: the folders under skills/ that git tracks.
my_skills() {
  git -C "$repo" ls-files skills | cut -d/ -f2 | sort -u | while read -r name; do
    if [ -d "$repo/skills/$name" ]; then echo "$name"; fi
  done
}

# Ask which of the given "name|skills folder" lines to use; prints the chosen folders.
pick() {
  found=$1 question=$2
  [ -n "$found" ] || { echo "no agents to choose from" >&2; return 1; }
  echo "$found" | awk -F'|' '{ printf "%d) %s  (%s)\n", NR, $1, $2 }' >&2
  printf '%s Numbers separated by spaces, a for all: ' "$question" >&2
  read -r answer </dev/tty || answer=
  [ "$answer" = a ] && answer=$(seq "$(echo "$found" | wc -l)")
  [ -n "$answer" ] || { echo "nothing selected" >&2; return 1; }
  for n in $answer; do
    dir=$(echo "$found" | awk -F'|' -v n="$n" 'NR == n { print $2 }')
    [ -n "$dir" ] || { echo "no agent numbered $n" >&2; return 1; }
    echo "$dir"
  done
}
