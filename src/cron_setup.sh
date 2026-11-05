#!/usr/bin/env bash
set -euo pipefail
CONFIG=""; PROJECT="$(cd "$(dirname "$0")/.." && pwd)"; INSTALL=0
while [[ $# -gt 0 ]]; do case "$1" in --config) CONFIG="$2"; shift 2;; --project) PROJECT="$2"; shift 2;; --install) INSTALL=1; shift;; *) echo "unknown option: $1" >&2; exit 2;; esac; done
[[ -n "$CONFIG" ]] || { echo "--config is required" >&2; exit 2; }
TIME=$(python3 - "$CONFIG" <<'PY'
import json,sys
x=json.load(open(sys.argv[1])); t=x.get('daily_time','')
if not t: raise SystemExit('daily_time is blank; choose a time first')
h,m=t.split(':'); print(f'{int(m)} {int(h)}')
PY
)
CMD="cd $PROJECT && python3 src/fdle_alert.py --config $CONFIG --today $PROJECT/today-export.json --snapshot $PROJECT/data/snapshot.json --status-log $PROJECT/logs/run-status.jsonl"
LINE="$TIME * * * $CMD >> $PROJECT/logs/cron.log 2>&1 # FED-FDLE-DAILY"
if [[ "$INSTALL" == 1 ]]; then (crontab -l 2>/dev/null | grep -v 'FED-FDLE-DAILY' || true; echo "$LINE") | crontab -; else echo "$LINE"; fi
