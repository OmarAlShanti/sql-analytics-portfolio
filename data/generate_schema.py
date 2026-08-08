"""
Generate a realistic CRM-style SQLite database for the analytics portfolio.

Tables: customers (with signup cohort + churn), orders, deals (pipeline).
Pure stdlib — no external dependencies. Run:  python data/generate_schema.py
"""
import os
import random
import sqlite3
from datetime import date, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), "crm.db")
rng = random.Random(42)
SEGMENTS = ["SMB", "Mid-Market", "Enterprise"]
PLAN_PRICE = {"SMB": 2400, "Mid-Market": 9600, "Enterprise": 24000}


def months_back(n: int) -> str:
    d = date.today().replace(day=1)
    for _ in range(n):
        d = (d.replace(day=1) - timedelta(days=1)).replace(day=1)
    return d.isoformat()


def main() -> None:
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.executescript("""
    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT,
        segment TEXT,
        signup_date TEXT,
        plan TEXT,
        churned INTEGER DEFAULT 0,
        churn_date TEXT
    );
    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date TEXT,
        amount REAL
    );
    CREATE TABLE deals (
        deal_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        deal_name TEXT,
        stage TEXT,
        amount REAL,
        close_date TEXT
    );
    """)

    for i in range(1, 2001):
        segment = rng.choice(SEGMENTS)
        signup = months_back(rng.randint(1, 24))
        churned = 1 if rng.random() < {"SMB": 0.22, "Mid-Market": 0.12, "Enterprise": 0.06}[segment] else 0
        churn_date = None
        if churned:
            churn_date = months_back(rng.randint(0, 11))
        cur.execute(
            "INSERT INTO customers VALUES (?,?,?,?,?,?,?)",
            (i, f"Customer {i:04d}", segment, signup, segment, churned, churn_date),
        )
        n_orders = rng.randint(1, 12)
        for o in range(1, n_orders + 1):
            cur.execute(
                "INSERT INTO orders VALUES (?,?,?,?)",
                (i * 100 + o, i, months_back(rng.randint(0, 23)), PLAN_PRICE[segment] * rng.uniform(0.9, 1.2)),
            )
        stage = rng.choices(
            ["appointmentscheduled", "qualified", "proposal", "closedwon", "closedlost"],
            weights=[25, 20, 15, 30, 10],
        )[0]
        cur.execute(
            "INSERT INTO deals VALUES (?,?,?,?,?,?)",
            (i, i, f"Deal for Customer {i:04d}", stage, PLAN_PRICE[segment] * rng.uniform(1, 3),
             months_back(rng.randint(0, 5)) if stage in ("closedwon", "closedlost") else None),
        )

    con.commit()
    con.close()
    print(f"Wrote {DB_PATH} (2,000 customers, orders, deals)")


if __name__ == "__main__":
    main()
