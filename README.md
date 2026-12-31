# Dataset Catalog Agent

Catalogues datasets with schema fingerprints, inferred column types, keyword search and join-candidate detection.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
{
  "catalog": [
    {
      "name": "sensor_readings",
      "rows": 2,
      "schema": {
        "device_id": "int",
        "temp": "float",
        "ts": "str"
      },
      "fingerprint": "27f8a6e0d5"
    },
    {
      "name": "devices",
      "rows": 2,
      "schema": {
        "device_id": "int",
        "room": "str"
      },
      "fingerprint": "7266c06c66"
    },
    {
      "name": "users",
      "rows": 1,
      "schema": {
        "user_id": "int",
        "name": "str"
      },
      "fingerprint": "8b78e74022"
    }
  ],
  "search_temp": [
    "sensor_readings"
  ],
  "joins": [
    {
      "left": "sensor_readings",
      "right": "devices",
      "on": "device_id"
    }
  ],
  "audit": [
    "fingerprint = hash of schema only, not data"
  ]
}
```

## Files

- `dataset_catalog_agent.py` — core logic
- `main.py` — CLI
- `sample_datasets.json` — sample input
- `tests/test_dataset_catalog_agent.py` — unit tests (7 passing)
- `REPORT.md` — build report
