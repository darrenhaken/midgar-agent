---
name: incident-notes
description: Run and write up an incident — triage, timeline and blameless postmortem — for homelab or work systems. Use when something is broken or down, or when asked for a postmortem or incident report.
metadata:
  hermes.category: homelab
  hermes.tags: incident, postmortem, troubleshooting
---

# Incident notes

## During (keep it moving)
1. **Impact**: what's broken, for whom, since when.
2. **Recent changes**: deploys, updates, config edits, auto-updates, power or network events.
3. **Hypotheses**: rank them; test the cheapest first. Log each step with a timestamp.
4. **Mitigate before you fix**: roll back, restart or route around. Confirm before destructive steps.

## After (blameless postmortem)
**Title — date — severity**
- Summary (2–3 lines)
- Impact & duration
- Timeline (UTC/local, key events)
- Root cause and contributing factors (systems, not people)
- What went well / what didn't
- Actions: owner, action, due. Focus on prevention and detection.
