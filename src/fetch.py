"""Optional FDLE automatic-download adapter.

This module does not scrape the interactive search form. The URL pattern is
kept behind an explicit opt-in and must be verified against current FDLE
instructions before production use.
"""
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import csv, io, json

DEFAULT_URL = "https://offender.fdle.state.fl.us/offender/publicDataFile.jsf"

def build_url(email, county, base_url=DEFAULT_URL):
    return base_url + "?" + urlencode({"email": email, "county": county, "mode": "auto"})

def parse_response(raw, content_type=""):
    text = raw.decode("utf-8-sig") if isinstance(raw, bytes) else raw
    stripped = text.strip()
    if not stripped:
        raise ValueError("FDLE response is empty")
    if "json" in content_type or stripped.startswith("["):
        data = json.loads(stripped)
        if not isinstance(data, list):
            raise ValueError("FDLE JSON response is not a list")
        return data
    rows = list(csv.DictReader(io.StringIO(text)))
    if not rows or not any((r.get("fdle_id") or r.get("PERSON_NBR") or r.get("PERSON_NUMBER")) for r in rows):
        raise ValueError("response is not a parseable export with a person-number field")
    return rows

def fetch(email, county, timeout=30, base_url=DEFAULT_URL):
    if not email or not county:
        raise ValueError("fetch requires an approved email and county")
    request = Request(build_url(email, county, base_url), headers={"User-Agent": "FED-FDLE-Ft-MuseAi/0.2"})
    with urlopen(request, timeout=timeout) as response:
        return parse_response(response.read(), response.headers.get("Content-Type", ""))
