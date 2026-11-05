"""Run status and missed-run health helpers."""
import json
from datetime import datetime, timezone
from pathlib import Path

def write_status(path, status, detail=""):
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    item = {"at": datetime.now(timezone.utc).isoformat(), "status": status, "detail": detail}
    with p.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(item) + "\n")
    return item

def latest_status(path):
    p = Path(path)
    if not p.exists(): return None
    lines = [line for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    return json.loads(lines[-1]) if lines else None

def needs_catchup(status, max_age_hours=25, now=None):
    if not status or status.get("status") != "success": return True
    now = now or datetime.now(timezone.utc)
    at = datetime.fromisoformat(status["at"].replace("Z", "+00:00"))
    return (now - at).total_seconds() > max_age_hours * 3600
