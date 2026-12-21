# Campus Lab Help Desk — CS-117

A small ICT lab project: a static help desk, fictional device inventory in SQLite, and an interactive backup estimator. No external Python packages are needed.

## Run

From this directory in PowerShell or a terminal:

```sh
python -m http.server 8000
```

Open `http://localhost:8000`. Use F12 → Network, reload, then click **Test missing resource (404)**. Stop the server with Ctrl+C. For local-only use on a network, add `--bind 127.0.0.1`.

In a separate terminal:

```sh
python backup_estimator.py
```

Open `devices.db` in DB Browser for SQLite, choose Execute SQL, open `queries.sql` and run each query separately. Alternatively run `python run_queries.py` to see all three. The database is already built from `devices_clean.csv`; `python build_database.py` recreates the inventory table from that CSV (use only on the fictional demo database).

## Files

- `index.html`, `style.css`: website and styling.
- `devices_raw.csv`, `devices_clean.csv`, `devices.db`: raw and corrected records, imported database.
- `queries.sql`, `run_queries.py`, `build_database.py`: SQL and repeatable database steps.
- `backup_estimator.py`: Python program with input validation.
- `report.md`: design, results, cloud/VM plan and limitations.
- `evidence/`: actual browser/network, SQL and test evidence.
- `docs/`: task plan, viva preparation and optional network diagnosis.

All data is fictional. The page does not collect tickets. Cloud sharing and a GitHub classmate review must be performed by the student with real account permissions; no evidence is fabricated.
