#!/usr/bin/env bash
# Install the bless skill into every agent that reads SKILL.md.
#
#   ./install.sh              # every tool found on this machine
#   ./install.sh --claude     # one tool at a time
#   ./install.sh --all        # force all known targets
#   ./install.sh --dry-run    # show where it would go
#
# It copies, never symlinks, so the repo can be moved or deleted afterwards.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL="$ROOT/skills/bless"
NAME="bless"

DRY=0
FORCE_ALL=0
declare -a WANTED=()

say() { printf '%s\n' "$*"; }

usage() {
  sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'
  exit 0
}

while [ $# -gt 0 ]; do
  case "$1" in
    --claude) WANTED+=("$HOME/.claude/skills") ;;
    --cursor) WANTED+=("$HOME/.cursor/skills" "$HOME/.agents/skills") ;;
    --codex)  WANTED+=("$HOME/.codex/skills") ;;
    --kimi)   WANTED+=("${KIMI_CODE_HOME:-$HOME/.kimi-code}/skills" "$HOME/.agents/skills") ;;
    --manus)  WANTED+=("$HOME/.manus/user-skills") ;;
    --agents) WANTED+=("$HOME/.agents/skills") ;;
    --all)    FORCE_ALL=1 ;;
    --dry-run) DRY=1 ;;
    -h|--help) usage ;;
    *) say "unknown option: $1"; exit 2 ;;
  esac
  shift
done

if [ ! -f "$SKILL/SKILL.md" ]; then
  say "cannot find $SKILL/SKILL.md — run this from the repository"
  exit 1
fi

# What already exists on this machine?
if [ ${#WANTED[@]} -eq 0 ] || [ "$FORCE_ALL" -eq 1 ]; then
  WANTED=()
  if [ -d "$HOME/.claude" ] || [ "$FORCE_ALL" -eq 1 ]; then WANTED+=("$HOME/.claude/skills"); fi
  if [ -d "$HOME/.cursor" ] || [ "$FORCE_ALL" -eq 1 ]; then WANTED+=("$HOME/.cursor/skills"); fi
  if [ -d "$HOME/.codex" ]  || [ "$FORCE_ALL" -eq 1 ]; then WANTED+=("$HOME/.codex/skills"); fi
  if [ -d "${KIMI_CODE_HOME:-$HOME/.kimi-code}" ] || [ "$FORCE_ALL" -eq 1 ]; then
    WANTED+=("${KIMI_CODE_HOME:-$HOME/.kimi-code}/skills")
  fi
  if [ -d "$HOME/.manus" ] || [ "$FORCE_ALL" -eq 1 ]; then WANTED+=("$HOME/.manus/user-skills"); fi
  if [ -d "$HOME/.agents" ]; then WANTED+=("$HOME/.agents/skills"); fi
fi

if [ ${#WANTED[@]} -eq 0 ]; then
  say "no agent directories found."
  say "pass one explicitly, for example: ./install.sh --claude"
  say "or copy skills/bless into your tool's skills folder by hand."
  exit 0
fi

# De-duplicate while keeping order.
declare -a TARGETS=()
for dir in "${WANTED[@]}"; do
  skip=0
  for seen in "${TARGETS[@]:-}"; do
    [ "$seen" = "$dir" ] && skip=1 && break
  done
  [ "$skip" -eq 0 ] && TARGETS+=("$dir")
done

for dir in "${TARGETS[@]}"; do
  dest="$dir/$NAME"
  if [ "$DRY" -eq 1 ]; then
    say "would install -> $dest"
    continue
  fi
  mkdir -p "$dir"
  rm -rf "$dest"
  cp -R "$SKILL" "$dest"
  say "installed -> $dest"
done

if [ "$DRY" -eq 0 ]; then
  say ""
  say "restart the agent (or start a new session) to pick it up."
fi
