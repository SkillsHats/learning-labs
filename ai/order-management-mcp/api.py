import sqlite3
from contextlib import closing

from fastapi import FastAPI, HTTPException

from seed import DB

app = FastAPI()
CUSTOMER = 7  # Fixed fictional session for local practice. No authentication.


def query(sql, *params):
    with closing(sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        return [dict(row) for row in db.execute(sql, params)]


@app.get("/me/orders")
def orders():
    return query("""SELECT id, placed FROM orders WHERE customer = ?
                    ORDER BY placed DESC, id DESC""", CUSTOMER)


def find_order(number):
    rows = query("""SELECT id, item, status, eta FROM orders
                    WHERE customer = ? AND id = ?""", CUSTOMER, number)
    if not rows:
        raise HTTPException(404, "Order unavailable")
    return rows[0]


@app.get("/orders/{number}")
def order(number: int):
    row = find_order(number)
    return {"id": row["id"], "item": row["item"], "status": row["status"]}


@app.get("/orders/{number}/tracking")
def tracking(number: int):
    row = find_order(number)
    return {"id": row["id"], "eta": row["eta"]}
