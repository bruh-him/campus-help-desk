"""Import the cleaned fictional CSV into SQLite using Python's standard library."""
import csv
import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
with (folder / "devices_clean.csv").open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

# The transaction rolls back if a constraint fails during import.
with sqlite3.connect(folder / "devices.db") as connection:
    connection.execute("BEGIN")
    connection.execute("DROP TABLE IF EXISTS devices")
    connection.execute("""
        CREATE TABLE devices (
            device_id TEXT PRIMARY KEY NOT NULL,
            device_type TEXT NOT NULL,
            status TEXT NOT NULL CHECK (status IN ('Active', 'Repair', 'Spare')),
            assigned_to TEXT NOT NULL
        )
    """)
    for row in rows:
        connection.execute("INSERT INTO devices VALUES (?, ?, ?, ?)", (
            row["device_id"], row["device_type"], row["status"], row["assigned_to"]
        ))
print(f"Imported {len(rows)} device records into devices.db")
