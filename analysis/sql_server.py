import argparse
import csv
import re
from itertools import islice
import pandas as pd
import pyodbc
from common import ROOT, DATA, TABLES, save

DATABASE = "CustomerRetentionCohorts"

def connect(server, database):
    return pyodbc.connect(
        f"DRIVER={{ODBC Driver 18 for SQL Server}};SERVER={server};DATABASE={database};"
        "Trusted_Connection=yes;Encrypt=yes;TrustServerCertificate=yes;",
        autocommit=True, timeout=10)

def run(cursor, file):
    script = (ROOT / "sql" / file).read_text()
    for batch in re.split(r"^GO\s*$", script, flags=re.MULTILINE | re.IGNORECASE):
        if batch.strip():
            cursor.execute(batch)
    return cursor

def load(cursor):
    run(cursor, "03_staging.sql")
    cursor.fast_executemany = True
    for name, table, width in [
        ("customers", "Customers", 1), ("orders", "Orders", 5),
        ("purchase_lines", "PurchaseLines", 5),
    ]:
        with (DATA / f"{name}.csv").open(encoding="utf-8", newline="") as source:
            rows = csv.reader(source)
            next(rows)
            query = f"INSERT #{table} VALUES ({', '.join(['?'] * width)})"
            while batch := list(islice(rows, 10_000)):
                cursor.executemany(query, batch)
        print(f"Staged {table}", flush=True)
    cursor.execute("INSERT #Snapshot VALUES (?)", (DATA / "snapshot.txt").read_text().strip())
    run(cursor, "04_import.sql")
    print("Project import committed", flush=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--server", default=r".\SQLEXPRESS")
    parser.add_argument("--skip-import", action="store_true")
    args = parser.parse_args()
    if not args.skip_import:
        with connect(args.server, "master") as connection:
            run(connection.cursor(), "01_database.sql")
    with connect(args.server, DATABASE) as connection:
        cursor = connection.cursor()
        if not args.skip_import:
            run(cursor, "02_schema.sql")
            load(cursor)
        run(cursor, "05_analytics_views.sql")
        for script in sorted((ROOT / "sql").glob("*.sql")):
            if int(script.name[:2]) <= 5:
                continue
            run(cursor, script.name)
            while cursor.description is None and cursor.nextset():
                pass
            if cursor.description:
                columns = [column[0] for column in cursor.description]
                rows = [tuple(row) for row in cursor.fetchall()]
                save(pd.DataFrame(rows, columns=columns), TABLES / f"sql_{script.stem}.csv")
            print(f"Ran {script.name}", flush=True)

if __name__ == "__main__":
    main()
