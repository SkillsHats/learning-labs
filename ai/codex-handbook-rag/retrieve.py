"""Offline retrieval experiment. No language model or simulated chatbot responses."""
import sqlite3
from pathlib import Path


def build_index(path):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE VIRTUAL TABLE sections USING fts5(office UNINDEXED, heading UNINDEXED, body)")
    for block in path.read_text(encoding="utf-8").split("\n## ")[1:]:
        heading, body = block.strip().split("\n", 1)
        office, section = heading.split(" / ")
        db.execute("INSERT INTO sections VALUES (?, ?, ?)", (office, section, body))
    return db

def search(db, terms, office=None):
    # Use the same ranking in both runs. Restrict candidates before taking top one.
    return db.execute(
        "SELECT office, heading, body FROM sections WHERE sections MATCH ? "
        "AND (? IS NULL OR office = ?) ORDER BY rank, rowid LIMIT 1",
        (terms, office, office),
    ).fetchone()


if __name__ == "__main__":
    db = build_index(Path(__file__).with_name("handbook.md"))
    terms = 'vacation days January'
    for office in (None, "London", "Toronto", "Berlin"):
        result = search(db, terms, office)
        print(office or "All offices", "->", " / ".join(result) if result else "No matching passage")
    db.close()
