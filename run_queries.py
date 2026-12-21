"""Execute the three queries and print their results."""
import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
with sqlite3.connect(folder / "devices.db") as connection:
    statements = (folder / "queries.sql").read_text(encoding="utf-8").split(";")
    for statement in statements:
        if not statement.strip():
            continue
        print(statement.strip())
        result = connection.execute(statement)
        print(" | ".join(column[0] for column in result.description))
        for row in result:
            print(" | ".join(str(value) for value in row))
        print()
