# midgar-agent

Personal agent suite: skills, subagents, instructions and MCP config, shared across
Claude (chat, mobile, Cowork, Claude Code) and Hermes Agent. **Git is the single source of truth**;
every other location is a symlink or a sync from here.

## Layout

| Path | What |
|---|---|
| `.claude-plugin/marketplace.json` | Makes this repo a Claude plugin marketplace |
| `plugins/core/skills/` | **Canonical portable skills** (agentskills.io spec), used by every harness |
| `plugins/claude-code/` | Claude-only extras: `agents/`, hooks, skills with Claude-only frontmatter |
| `instructions/AGENTS.md` | Global instructions → `~/.agents/AGENTS.md` |
| `instructions/CLAUDE.md` | `@~/.agents/AGENTS.md` + Claude notes → `~/.claude/CLAUDE.md` |
| `instructions/hermes/SOUL.md` | Hermes identity → `~/.hermes/SOUL.md` |
| `hermes/config.fragment.yaml` | Snippet for the default `~/.hermes/config.yaml` |
| `hermes/profiles/<name>/` | Hermes profile distributions: `distribution.yaml`, `SOUL.md`, `config.yaml`, `mcp.json` |
| `mcp/servers.json` + `render.py` | Canonical MCP list (`${VAR}` refs only) → `build/` per harness |
| `machines/<hostname>/` | Per-machine overlays (optional `install.sh`) |
| `prompts/`, `templates/`, `evals/` | Non-skill prompts, templates, skill evals |
| `scripts/install.sh` | Idempotent per-skill symlinker (`--dry-run` supported) |
| `scripts/validate.py` | Lint: names, descriptions, portable frontmatter, versions, budget |

## Setup

```bash
scripts/install.sh --dry-run && scripts/install.sh
echo 'export MIDGAR_AGENT="$HOME/code/haken/midgar-agent"' >> ~/.zshrc
```

- **claude.ai / mobile / Cowork:** Customize → Plugins → Add marketplace → `<github-user>/midgar-agent`,
  install `core` (and `claude-code` for Cowork), enable *Sync automatically*.
- **Hermes default profile:** merge `hermes/config.fragment.yaml` into `~/.hermes/config.yaml`.
- **Hermes profiles:** `scripts/install-hermes-profiles.sh` installs or updates `homelab`, `research`, `personal`
  (`kraken` is a placeholder, skipped until its `.placeholder` file is removed)
  from this checkout (copies, not links: re-run after changes). Each profile reads the shared skills via `external_dirs`.

## Workflow

1. Add or edit a skill (or ask an agent to use the `new-skill` skill).
2. `python3 scripts/validate.py`
3. Bump the plugin `version` in **both** `marketplace.json` and its `plugin.json`. Without a bump, claude.ai won't update.
4. Commit and push.

Weekly: review skills Hermes authored in `~/.hermes/skills/`; promote good ones into `plugins/core/skills/`.

## Skills

| Pack | Skills |
|---|---|
| Leadership | `one-on-one-prep`, `weekly-update`, `decision-memo`, `meeting-actions` |
| Productivity | `weekly-review`, `daily-plan`, `inbox-triage` |
| Research | `research-brief`, `compare-options`, `summarise-source` |
| Homelab | `home-assistant-change`, `service-runbook`, `incident-notes` |
| Meta | `new-skill` |

## Rules

- Portable skills: frontmatter limited to `name`, `description`, `license`, `compatibility`, `metadata`.
- No secrets in git: `${VAR}` references only; values live in 1Password / `~/.hermes/.env`.
- Keep the skill count lean: descriptions share a fixed listing budget in Claude Code.
- Keep this repo **private**.
