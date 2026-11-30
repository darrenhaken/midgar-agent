#!/usr/bin/env bash
# Idempotent symlinker. Usage: scripts/install.sh [--dry-run]
# - per-skill symlinks into ~/.claude/skills and ~/.agents/skills (never a whole-dir link)
# - AGENTS.md -> ~/.agents/AGENTS.md, CLAUDE.md -> ~/.claude/CLAUDE.md, SOUL.md -> ~/.hermes/SOUL.md
# Existing real files are backed up to <file>.bak.<timestamp>, never overwritten.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
DRY=0; [[ "${1:-}" == "--dry-run" ]] && DRY=1
TS="$(date +%Y%m%d%H%M%S)"

run() { if (( DRY )); then echo "  [dry] $*"; else "$@"; fi; }

link() { # link <src> <dest>
  local src="$1" dest="$2"
  run mkdir -p "$(dirname "$dest")"
  if [[ -L "$dest" ]]; then
    [[ "$(readlink "$dest")" == "$src" ]] && { echo "  ok   $dest"; return; }
    run rm "$dest"
  elif [[ -e "$dest" ]]; then
    echo "  backup $dest -> $dest.bak.$TS"; run mv "$dest" "$dest.bak.$TS"
  fi
  run ln -s "$src" "$dest"; echo "  link $dest -> $src"
}

echo "Skills (core = portable, claude-code = Claude-only):"
for dir in "$REPO"/plugins/core/skills/*/; do
  [[ -f "$dir/SKILL.md" ]] || continue
  name="$(basename "$dir")"
  link "${dir%/}" "$HOME/.claude/skills/$name"
  link "${dir%/}" "$HOME/.agents/skills/$name"
done
for dir in "$REPO"/plugins/claude-code/skills/*/; do
  [[ -f "$dir/SKILL.md" ]] || continue
  link "${dir%/}" "$HOME/.claude/skills/$(basename "$dir")"
done

echo "Instructions:"
link "$REPO/instructions/AGENTS.md" "$HOME/.agents/AGENTS.md"
link "$REPO/instructions/CLAUDE.md" "$HOME/.claude/CLAUDE.md"
link "$REPO/instructions/hermes/SOUL.md" "$HOME/.hermes/SOUL.md"

HOST="$(hostname -s)"
if [[ -x "$REPO/machines/$HOST/install.sh" ]]; then
  echo "Machine overlay: $HOST"; run "$REPO/machines/$HOST/install.sh"
fi

cat <<MSG

Next:
  1. Hermes: add to ~/.hermes/config.yaml (see hermes/config.fragment.yaml) and
     export MIDGAR_AGENT="$REPO" in your shell profile.
  2. If you link plugins in Claude Code from this repo locally, set
     "syncClaudeAiPlugins": false on this machine to avoid @synced duplicates.
  3. claude.ai: Customize > Plugins > Add marketplace > <github-user>/midgar-agent, enable Sync automatically.
MSG
