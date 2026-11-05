# Setup — plain-language steps

## 1. Install

Use Python 3.9 or newer. No third-party Python package is required.

```bash
cd fdle-daily-alert
python3 -m unittest discover -s tests -v
```

## 2. Choose one area and one time

Copy `examples/config-example.json` to a private settings file. Fill in exactly one area mode and a local 24-hour daily time. Do not use the Boynton Beach example unless that is truly the area you want.

```bash
cp examples/config-example.json config.json
```

`config.json` is ignored by Git. Never put passwords or private credentials in the repository.

## 3. Provide the day's list

Until the automatic FDLE download route is tested and approved, download the list through the official FDLE process and save it as JSON or CSV. Do not use a third-party map as the source of record.

## 4. Run the first baseline

```bash
python3 src/fdle_alert.py --config config.json --today /path/to/today.json --snapshot data/snapshot.json
```

The first successful run saves the baseline and prints no person alert.

## 5. Run the second check

Use a new export. An unchanged export should print a quiet result. Add a synthetic record only in a test copy to prove the alert format.

## 6. Install timers only after the manual test works

```bash
bash src/cron_setup.sh --config "$PWD/config.json" --project "$PWD" --install
bash src/cron_reset.sh --config "$PWD/config.json" --project "$PWD" --install
crontab -l
```

The scripts install entries but do not invent a time. The daily command still needs an input source; use a wrapper or approved fetch configuration once that route has been verified.

## Troubleshooting

- **No alert on first run:** expected; it creates the baseline.
- **Empty input:** expected safe stop; the old snapshot is kept.
- **All records appear new:** stop and inspect the stable ID header before accepting the run.
- **No output for many days:** inspect `logs/run-status.jsonl` and the cron log; quiet means successful and unchanged only when a successful heartbeat exists.
- **After a VM reset:** run the reset script and inspect `crontab -l`.
