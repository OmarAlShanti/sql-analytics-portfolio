"""
Run every analytical query in queries/ against the generated CRM database
and print the results. Run:  python run_queries.py
"""
import glob
import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "data", "crm.db")
QUERIES_DIR = os.path.join(os.path.dirname(__file__), "queries")


def main() -> None:
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    for path in sorted(glob.glob(os.path.join(QUERIES_DIR, "*.sql"))):
        name = os.path.basename(path)
        sql = open(path, encoding="utf-8").read()
        print(f"\n=== {name} ===")
        try:
            rows = con.execute(sql).fetchall()
            if not rows:
                print("  (no rows)")
                continue
            headers = rows[0].keys()
            print("  " + " | ".join(headers))
            for r in rows[:12]:
                print("  " + " | ".join(str(r[h]) for h in headers))
            if len(rows) > 12:
                print(f"  ... {len(rows) - 12} more rows")
        except Exception as e:
            print(f"  ERROR: {e}")
    con.close()


if __name__ == "__main__":
    main()
