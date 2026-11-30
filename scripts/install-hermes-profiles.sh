#!/usr/bin/env bash
# Install or update every Hermes profile in hermes/profiles/ from this checkout.
# Usage: scripts/install-hermes-profiles.sh [profile ...]   (default: all)
# Needs the `hermes` CLI and MIDGAR_AGENT exported (profiles reference shared skills).
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
command -v hermes >/dev/null || { echo "hermes CLI not found"; exit 1; }
[[ -n "${MIDGAR_AGENT:-}" ]] || echo "WARN: MIDGAR_AGENT not set; profiles won't find shared skills."

profiles=("$@")
[[ ${#profiles[@]} -eq 0 ]] && profiles=($(ls "$REPO/hermes/profiles"))

for p in "${profiles[@]}"; do
  src="$REPO/hermes/profiles/$p"
  [[ -f "$src/distribution.yaml" ]] || { echo "skip $p (no distribution.yaml)"; continue; }
  [[ -f "$src/.placeholder" ]] && { echo "skip $p (placeholder; delete .placeholder to enable)"; continue; }
  if hermes profile info "$p" >/dev/null 2>&1; then
    echo "update  $p"; hermes profile update "$p" --yes
  else
    echo "install $p"; hermes profile install "$src" --name "$p" --alias --yes
  fi
done
echo "Done. Copy each profile's .env.EXAMPLE to .env if keys are required, then run '<profile> setup' to pick a model."
