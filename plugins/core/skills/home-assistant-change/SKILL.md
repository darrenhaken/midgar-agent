---
name: home-assistant-change
description: Plan and safely make a Home Assistant change — automation, script, scene, dashboard, integration or device. Use for any Home Assistant (HA) build, edit, fix or cleanup request.
metadata:
  hermes.category: homelab
  hermes.tags: home-assistant, automation, smart-home
---

# Home Assistant change

## Before changing anything
1. Restate the goal and the trigger → condition → action in plain words.
2. Inspect current state: relevant entities, existing automations or scripts that touch them, and the integration (e.g. Hue, Nest, HomeKit bridge).
3. Prefer native options (helpers, built-in triggers) over Jinja templates. Use `entity_id`, not `device_id`.
4. If an HA best-practices skill or guide is available via tools, read it first.

## Make the change
- Show the YAML or config diff and **get confirmation** before applying.
- Choose the automation `mode` deliberately (single / restart / queued / parallel).
- For renames, find and update every consumer (automations, dashboards, scripts) first.
- Take a backup before risky changes (integration removal, core updates, mass edits).

## After
- Trigger or test it; check traces or logs.
- Summarise: what changed, how to roll back, anything to watch.
