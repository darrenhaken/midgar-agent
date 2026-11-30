---
name: service-runbook
description: Write or update a runbook for a self-hosted service in my homelab (Docker or Portainer stack). Use when adding a service, documenting how something is deployed, or asked how to run, update, back up or recover a service.
metadata:
  hermes.category: homelab
  hermes.tags: runbook, docker, self-hosting
---

# Service runbook

Produce a markdown runbook. Ask for anything missing; never guess at ports, paths or credentials.

## Template
**<Service>** — purpose in one line
- **Where**: host or VM, stack name, compose or config location (Git-synced stack?)
- **Access**: internal URL, reverse proxy route, auth (e.g. Authentik / Zero Trust / Tailscale)
- **Config & data**: volumes, what's precious vs disposable
- **Secrets**: where they live (e.g. 1Password item name). **Never write secret values.**
- **Deploy / update**: exact steps; is auto-update (e.g. Watchtower) on?
- **Backup & restore**: what, where, how to test a restore
- **Health checks**: how to tell it's working
- **Common failures**: symptom → cause → fix
- **Dependencies**: what it needs, what depends on it
- **Last verified**: date
