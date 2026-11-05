#!/usr/bin/env bash
set -euo pipefail
CONFIG=""; PROJECT="$(cd "$(dirname "$0")/.." && pwd)"; INSTALL=0
while [[ $# -gt 0 ]]; do case "$1" in --config) CONFIG="$2"; shift 2;; --project) PROJECT="$2"; shift 2;; --install) INSTALL=1; shift;; *) echo "unknown option: $1" >&2; exit 2;; esac; done
[[ -n "$CONFIG" ]] || { echo "--config is required" >&2; exit 2; }
DAILY=$(bash "$PROJECT/src/cron_setup.sh" --config "$CONFIG" --project "$PROJECT")
CURRENT=$(crontab -l 2>/dev/null || true)
if ! grep -q 'FED-FDLE-DAILY' <<<"$CURRENT"; then
  if [[ "$INSTALL" == 1 ]]; then (printf '%s
' "$CURRENT" | grep -v 'FED-FDLE-DAILY' || true; echo "$DAILY") | crontab -; echo "Restored FED-FDLE-DAILY"; else echo "$DAILY"; fi
fi
