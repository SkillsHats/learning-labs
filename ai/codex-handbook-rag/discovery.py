"""Compare a keyword baseline with MiniLM using the same handbook. No chat model."""
import re
import sqlite3
import sys
from pathlib import Path

import fastembed
import numpy as np

from retrieve import build_index, search

MODEL = "sentence-transformers/all-MiniLM-L6-v2"
QUESTION = "I have three vacation days left. Can I use them in January?"
PARAPHRASE = "Can I roll my time off into the new year?"
PAYOUT = "Can I get paid for unused vacation days?"
HOURS = "When does the office open?"


def keywords(question):
    # Match any token. Keep user text out of the FTS query grammar.
    return " OR ".join(f'"{word}"' for word in re.findall(r"\w+", question))


def label(row):
    return f"{row[0]} / {row[1]}" if row else "No passage"

def main():
    print(f"Python {sys.version.split()[0]}, SQLite {sqlite3.sqlite_version}, "
          f"FastEmbed {fastembed.__version__}, NumPy {np.__version__}, {MODEL}")
    db = build_index(Path(__file__).with_name("handbook.md"))
    model = fastembed.TextEmbedding(MODEL)
    rows = db.execute("SELECT office, heading, body FROM sections ORDER BY rowid").fetchall()
    questions = [QUESTION, PARAPHRASE, PAYOUT, HOURS]
    vectors = np.array(list(model.embed([row[2] for row in rows] + questions)))
    vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
    print(f"Dimensions {vectors.shape[1]}. Body only. Cosine similarity, not confidence.")
    scores = dict(zip(questions, vectors[len(rows):] @ vectors[:len(rows)].T))

    def rank(question, office=None, reverse=False):
        pairs = list(zip(rows, scores[question]))
        if reverse:
            pairs.reverse()
        return sorted(((r, score) for r, score in pairs if office is None or r[0] == office),
                      key=lambda item: item[1], reverse=True)

    for question in questions:
        print("\n", question)
        for office in (None, "London", "Toronto", "Berlin") if question == QUESTION else (None, "London"):
            candidates = rank(question, office)
            assert candidates == rank(question, office, reverse=True)
            lexical = search(db, keywords(question), office)
            print(office or "Any", "| FTS5 OR:", label(lexical), "| MiniLM:",
                  ", ".join(f"{label(r)} {score:.3f}" for r, score in candidates) or "No passage")

    assert rank(QUESTION)[0][0][0] == "Toronto"
    assert not rank(QUESTION, "Berlin")
    for office, limit in (("Toronto", "two"), ("London", "five")):
        assert limit in rank(QUESTION, office)[0][0][2].split()
    assert rank(PARAPHRASE, "London")[0][0][1] == "Annual leave"
    assert rank(HOURS, "London")[0][0][1] == "Office hours"
    assert rank(PAYOUT, "London")[0][1] > rank(QUESTION, "London")[0][1]
    assert search(db, keywords(QUESTION), "London")[1] == "Annual leave"
    print("\nUnsupported payout question still retrieves a passage. Check support separately.")
    print("Passed ranking, office, empty result, reversed candidate order and control checks.")
    db.close()


if __name__ == "__main__":
    main()
