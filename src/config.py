"""Configuration loading and validation."""
import json
from pathlib import Path

VALID_MODES = {"neighborhood", "expanded", "quick"}
VALID_RADII = {"0.25", "0.5", "1", "2", "3", "4", "5"}

def load_config(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_config(data)
    return data

def validate_config(data):
    if not isinstance(data, dict):
        raise ValueError("config must be a JSON object")
    if not data.get("daily_time"):
        raise ValueError("daily_time is blank; choose a time before installing timers")
    area = data.get("area")
    if not isinstance(area, dict) or area.get("mode") not in VALID_MODES:
        raise ValueError("area.mode must be neighborhood, expanded, or quick")
    mode = area["mode"]
    fields = {k: str(area.get(k, "")).strip() for k in ("address", "city", "county", "zip", "first_name", "last_name")}
    if mode == "neighborhood" and not all(fields[k] for k in ("address", "city", "zip")):
        raise ValueError("neighborhood needs address, city, and zip")
    if mode == "expanded" and not any(fields[k] for k in ("first_name", "last_name", "city", "county", "zip")):
        raise ValueError("expanded needs at least one search field")
    if mode == "quick" and not all(fields[k] for k in ("first_name", "last_name")):
        raise ValueError("quick needs first_name and last_name")
    if mode == "neighborhood" and str(area.get("radius", "1")) not in VALID_RADII:
        raise ValueError("radius must be 1/4, 1/2, 1, 2, 3, 4, or 5 miles")
    if int(data.get("sanity_floor", 1)) < 1:
        raise ValueError("sanity_floor must be at least 1")
    return True
