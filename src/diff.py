"""Pure comparison logic."""
def stable_id(record):
    value = record.get("fdle_id") or record.get("PERSON_NBR") or record.get("person_number")
    return str(value).strip() if value is not None else ""

def normalize(records):
    result = {}
    for record in records:
        key = stable_id(record)
        if key:
            result[key] = dict(record)
    return result

def find_new(today, previous):
    old = normalize(previous)
    return [record for key, record in normalize(today).items() if key not in old]

def find_changes(today, previous):
    old = normalize(previous)
    changes = []
    for key, record in normalize(today).items():
        if key in old and (record.get("designation") != old[key].get("designation") or record.get("zip") != old[key].get("zip")):
            changes.append((old[key], record))
    return changes
