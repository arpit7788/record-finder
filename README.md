# Record Finder

A sanitized, synthetic-data demo of a file-matching tool: match a list of record requests against a file inventory and report exactly what was found, duplicated, or missing. Python standard library only — no installs, runs anywhere Python does.

## Problem
Operations teams receive request lists ("find the file for ID X") and a large, messy file store. Checking by hand is slow and error-prone; partial or silent results create downstream rework.

## How it works
1. Read requests CSV (`request_id,record_key`).
2. Read file inventory CSV (`record_key,file_name`) — or scan a folder.
3. Normalize keys (case/whitespace) and match.
4. Write three outputs:
   - `matches.csv` — one row per matched request
   - `exceptions.csv` — requests with no file, and requests with duplicate files
   - `summary.txt` — counts that reconcile: requested = matched + missing + duplicate

Reconciliation is the point: every request is accounted for exactly once, so a run can be audited instead of trusted.

## Run
```bash
python record_finder.py requests.csv inventory.csv --out out/
python record_finder.py --demo     # synthetic sample, no files needed
python -m pytest -q
```

## Files
- `record_finder.py` — matcher, CSV I/O, summary, CLI, synthetic demo data
- `test_record_finder.py` — pytest suite (match, missing, duplicate, normalization, reconciliation)

All data is synthetic. No real people, organizations, or records are included.
