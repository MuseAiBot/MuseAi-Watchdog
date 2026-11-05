# FED FDLE Ft MuseAi — Specification

## Purpose

One installation represents one area. It checks a daily FDLE export and reports identifiers that are present today but absent from the last successful snapshot.

## Source of record

The official FDLE Sexual Offender and Predator Search and its approved data-download process are the source of record. PBSO SPOT is a Palm Beach County reference layer. FamilyWatchdog is inspiration only and is never used as the source of record.

## Search modes represented by the area file

- Neighborhood: address, city, ZIP, and radius of 1/4, 1/2, 1, 2, 3, 4, or 5 miles.
- Expanded: at least one of first name, last name, city, county, or ZIP.
- Quick: first and last name for a known person.
- Designation is separate: sexual offender or sexual predator.

## Record model

The normalised record uses `fdle_id` (the FDLE person number), name, designation, address, city, ZIP, optional offense, optional registration date, and source timestamp. `fdle_id` must be confirmed against a real export before production use. The parser accepts common header spellings such as `PERSON_NBR`, `PERSON_NUMBER`, and `FDLE_ID`.

## Compare rules

1. Load the last successful snapshot.
2. Reject an empty export or an export below the configured sanity floor; keep the old snapshot and send no new-person alert.
3. Compare by stable FDLE person number, never by name alone.
4. New identifiers are labelled `new to this area`.
5. A `newly registered` label is allowed only when the source includes registration evidence.
6. Known-ID designation/address changes are reported separately only when enabled.
7. Replace the snapshot only after validation and comparison succeed.
8. Snapshot replacement is atomic: write, flush, fsync, then `os.replace`.

## Timers and health

The daily timer is the alert job. The reset timer reads the same configuration and verifies that the daily timer exists and is enabled. If it is missing or disabled, it reinstalls it. A health log records success, empty input, fetch failure, parse failure, and snapshot failure. Silence is normal only after a successful run; operational failures must be visible in the status output.

## Open verification items

- Confirm the FDLE automatic-download endpoint and current file format with a real approved request.
- Confirm the person-number field is stable in a real export.
- Choose the user's actual area and daily time; the examples are not defaults.
- Run a live baseline, a second identical run, and a synthetic new-record test.
