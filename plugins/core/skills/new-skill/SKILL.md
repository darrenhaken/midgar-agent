---
name: new-skill
description: Create a new skill in the midgar-agent repo following its conventions. Use when asked to add, draft, or capture a workflow as a skill, or to promote a Hermes-authored skill into the repo.
license: Proprietary
metadata:
  hermes.category: meta
  hermes.tags: skills, authoring
---

# New skill

Create skills that work in every harness (Claude chat/Cowork/Code, Hermes, Codex).

## Where it goes

- Portable skill → `plugins/core/skills/<name>/SKILL.md`
- Needs Claude-only frontmatter (`allowed-tools`, `model`, `context`, `disable-model-invocation`, `argument-hint`) → `plugins/claude-code/skills/<name>/SKILL.md`

## Rules

1. `name`: lowercase, digits, hyphens, 1–64 chars, **must equal the folder name**. Never `synced`.
2. `description`: under ~300 chars. Say what it does **and when to use it**, trigger words first.
3. Portable skills may only use: `name`, `description`, `license`, `compatibility`, `metadata`. Hermes extras go under `metadata` as `hermes.*` keys.
4. Keep SKILL.md under 500 lines. Move detail to `references/*.md`, code to `scripts/`, files to `assets/`, and link them from SKILL.md.
5. Skills meant for mobile/claude.ai must be pure instructions, or scripts runnable in a sandbox: no local paths, no stdio MCP.
6. No secrets, ever. Reference env vars by name.

## Steps

1. Confirm the name, the trigger ("use when…") and which plugin it belongs in.
2. Create the folder and SKILL.md using the template below.
3. Optionally add `evals/<name>/evals.json` with 2–3 example prompts and expected behaviour.
4. Run `python3 scripts/validate.py`.
5. Bump `version` for the plugin in `.claude-plugin/marketplace.json` and its `plugin.json` (they must match), then commit.

## Template

```markdown
---
name: <name>
description: <What it does>. Use when <triggers>.
---

# <Title>

## When to use
## Steps
## Output
```
