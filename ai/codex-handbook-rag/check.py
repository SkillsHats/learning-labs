"""Inspect the actual source without sending a model request to Codex."""
from ask import retrieve

question = "I have three vacation days left. Can I use them in January?"
print("Selected office: London")
print(question)
row = retrieve("London", question)
print(row["source"])
print(row["body"])
