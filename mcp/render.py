#!/usr/bin/env python3
"""Render mcp/servers.json into per-harness config under build/ (gitignored).

build/claude.mcp.json      -> paste into ~/.claude.json "mcpServers" or a project .mcp.json
build/hermes.mcp.yaml      -> paste under mcp_servers: in ~/.hermes/config.yaml
Warns about ${VARS} not set in the current environment.
"""
import json, os, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
servers = {k: v for k, v in json.loads((root / "mcp/servers.json").read_text())["servers"].items()
           if v.get("enabled", True)}
for s in servers.values():
    s.pop("enabled", None)

missing = sorted({v for v in re.findall(r"\$\{(\w+)", json.dumps(servers)) if v not in os.environ})
if missing:
    print("WARNING: unset env vars:", ", ".join(missing))

out = root / "build"
out.mkdir(exist_ok=True)
(out / "claude.mcp.json").write_text(json.dumps({"mcpServers": servers}, indent=2) + "\n")

def yaml(obj, ind=0):
    pad = "  " * ind
    lines = []
    for k, v in obj.items():
        if isinstance(v, dict):
            lines.append(f"{pad}{k}:"); lines += yaml(v, ind + 1)
        elif isinstance(v, list):
            lines.append(f"{pad}{k}:"); lines += [f"{pad}  - {json.dumps(i)}" for i in v]
        else:
            lines.append(f"{pad}{k}: {json.dumps(v)}")
    return lines

(out / "hermes.mcp.yaml").write_text("mcp_servers:\n" + "\n".join(yaml(servers, 1)) + "\n")
print(f"Rendered {len(servers)} server(s) to build/")
