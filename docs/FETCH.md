# FDLE fetch status

The interactive FDLE search form is deliberately not scraped. `src/fetch.py` supports an opt-in county automatic-download URL pattern:

`https://offender.fdle.state.fl.us/offender/publicDataFile.jsf?email=EMAIL&county=COUNTY&mode=auto`

This is a code adapter, not proof that the endpoint is currently available, authorized for every use, or in a particular file format. Test with a real approved email and current FDLE instructions. Until the test succeeds and the format is confirmed, use a manually downloaded export.
