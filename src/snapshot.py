"""Safe JSON snapshot persistence with atomic replacement."""
import json, os, tempfile
from pathlib import Path
try:
    from .diff import normalize
except ImportError:
    from diff import normalize

def load_snapshot(path):
    p = Path(path)
    if not p.exists():
        return []
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("snapshot must contain a JSON list")
    return data

def save_snapshot(path, records):
    records = list(normalize(records).values())
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=target.name + ".", dir=str(target.parent), text=True)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(records, handle, indent=2, sort_keys=True)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_name, target)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)
