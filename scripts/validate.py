#!/usr/bin/env python3
"""Lint skills and manifests. Exit 1 on errors.
- name matches folder, valid chars, not 'synced'
- description present, <=1024 chars (warn >300)
- portable (core) skills use only spec frontmatter keys
- plugin versions match between marketplace.json and plugin.json
- total description chars vs a rough listing budget
"""
import json, re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
SPEC = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
BUDGET = 20000  # rough: ~1% of a 200k-token context in chars; tune as needed
errors, warns, total = [], [], 0

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m: return None
    fm, key = {}, None
    for line in m.group(1).splitlines():
        if re.match(r"^[A-Za-z][\w-]*:", line):
            key, _, val = line.partition(":"); key = key.strip(); fm[key] = val.strip()
        elif key and line.startswith((" ", "\t")):
            fm[key] = (fm[key] + " " + line.strip()).strip()
    return fm

for skill in sorted(root.glob("plugins/*/skills/*/SKILL.md")):
    folder, plugin = skill.parent.name, skill.parts[-4]
    rel = skill.relative_to(root)
    fm = frontmatter(skill.read_text())
    if fm is None: errors.append(f"{rel}: missing frontmatter"); continue
    name, desc = fm.get("name", ""), fm.get("description", "")
    if name != folder: errors.append(f"{rel}: name '{name}' != folder '{folder}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name or "") or len(name) > 64:
        errors.append(f"{rel}: invalid name '{name}'")
    if name == "synced": errors.append(f"{rel}: 'synced' is reserved")
    if not desc: errors.append(f"{rel}: missing description")
    elif len(desc) > 1024: errors.append(f"{rel}: description > 1024 chars")
    elif len(desc) > 300: warns.append(f"{rel}: description {len(desc)} chars (aim <300)")
    if plugin == "core" and (extra := set(fm) - SPEC):
        errors.append(f"{rel}: non-portable keys {sorted(extra)}; move to plugins/claude-code or metadata")
    if len(skill.read_text().splitlines()) > 500: warns.append(f"{rel}: >500 lines")
    total += len(desc)

mk = json.loads((root / ".claude-plugin/marketplace.json").read_text())
for p in mk["plugins"]:
    pj = root / p["source"] / ".claude-plugin/plugin.json"
    if not pj.exists(): errors.append(f"{pj}: missing"); continue
    v = json.loads(pj.read_text()).get("version")
    if v != p.get("version"): errors.append(f"{p['name']}: marketplace {p.get('version')} != plugin.json {v}")

# Hermes profiles
FORBIDDEN = {".env", "auth.json", "memories", "sessions", "state.db", "logs"}
for prof in sorted((root / "hermes/profiles").glob("*/")):
    dist = prof / "distribution.yaml"
    if not dist.exists(): errors.append(f"{prof.name}: missing distribution.yaml"); continue
    m = re.search(r"^name:\s*(\S+)", dist.read_text(), re.M)
    if not m or m.group(1) != prof.name: errors.append(f"{prof.name}: distribution.yaml name must equal folder")
    if not (prof / "SOUL.md").exists(): warns.append(f"{prof.name}: no SOUL.md")
    for f in FORBIDDEN & {c.name for c in prof.iterdir()}:
        errors.append(f"{prof.name}: must not contain {f}")

if total > BUDGET: warns.append(f"total description chars {total} > budget {BUDGET}")
for w in warns: print("WARN ", w)
for e in errors: print("ERROR", e)
print(f"{len(errors)} error(s), {len(warns)} warning(s), {total} description chars")
sys.exit(1 if errors else 0)
