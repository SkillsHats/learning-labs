import sqlite3
from contextlib import closing
from pathlib import Path

DB = Path(__file__).with_name("practice.sqlite3")

if __name__ == "__main__":
    with closing(sqlite3.connect(DB)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY, customer INTEGER, placed TEXT,
            item TEXT, status TEXT, eta TEXT
        )""")
        db.executemany("INSERT OR REPLACE INTO orders VALUES (?, ?, ?, ?, ?, ?)", [
            (1050, 7, "2026-05-10", "Cable", "Delivered", None),
            (1024, 7, "2026-05-12", "Keyboard", "Shipped", "Friday"),
            (1025, 8, "2026-05-13", "Mouse", "Processing", None),
        ])
        print(db.execute("SELECT count(*) FROM orders").fetchone()[0], "orders")
