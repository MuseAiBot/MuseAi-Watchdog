#!/usr/bin/env python3
"""Compare a supplied FDLE export with a saved snapshot."""
import argparse, csv, json
from pathlib import Path
from datetime import datetime, timezone
from diff import find_new, find_changes
from snapshot import load_snapshot, save_snapshot
from config import load_config
from check_health import write_status

WARNING = "Awareness only. Never approach or harass anyone. Registry addresses may be transient or outdated; positive identification requires fingerprint comparison. An empty result is not a safety guarantee."

def read_records(path):
    p = Path(path)
    if p.suffix.lower() == ".json":
        data = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(data, list): raise ValueError("today JSON must be a list")
        return data
    with p.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))

def format_alert(records, area="configured area"):
    lines = [f"FED FDLE Ft MuseAi — new records", f"Area: {area}", f"Checked: {datetime.now(timezone.utc).isoformat()}", f"New to this area: {len(records)}", ""]
    for r in records:
        lines += [f"- FDLE person number: `{r.get('fdle_id') or r.get('PERSON_NBR')}`", f"  Name: {r.get('name', 'not provided')}", f"  Designation: {r.get('designation', 'not provided')}", f"  Location shown by source: {r.get('city', '')}, {r.get('zip', '')}"]
    return "\n".join(lines + ["", WARNING])

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True); ap.add_argument("--today", required=True); ap.add_argument("--snapshot", required=True); ap.add_argument("--status-log", default="logs/run-status.jsonl")
    args = ap.parse_args(argv)
    try:
        cfg = load_config(args.config); today = read_records(args.today)
        if len(today) < int(cfg.get("sanity_floor", 1)):
            write_status(args.status_log, "empty_or_below_floor", str(len(today))); return 0
        previous = load_snapshot(args.snapshot)
        new = find_new(today, previous)
        changes = find_changes(today, previous) if cfg.get("report_status_changes") else []
        first_run = not Path(args.snapshot).exists()
        save_snapshot(args.snapshot, today)
        write_status(args.status_log, "success", f"records={len(today)} new={len(new)}")
        if not first_run and new: print(format_alert(new, cfg["area"]))
        elif changes: print(f"Known-ID changes: {len(changes)}")
        return 0
    except Exception as exc:
        write_status(args.status_log, "failure", str(exc)); raise

if __name__ == "__main__": raise SystemExit(main())
