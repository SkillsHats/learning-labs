# Codex CLI expense summary

Use the Codex CLI to create a small Python script that totals sample expenses by category. The five rows in `expenses.csv` are fictional.

## Follow along

1. Open this folder in a terminal with Codex already signed in. Install Python 3 and Git if needed.
2. Start `codex`. Type `@` in the prompt box and select `expenses.csv`.
3. Ask Codex to create only `summarize.py` using the Python standard library. Ask it to use `Decimal`, total the `amount` by `category`, and print categories in alphabetical order with two decimal places.
4. Inspect the change with `/diff`. Use `/quit` and run `python3 summarize.py expenses.csv` from this folder.

Expected output, with whitespace depending on the script:

```text
Food 20.00
Supplies 15.00
Transit 8.00
```

Use `codex resume --last` from this folder to continue the conversation. For practice, add a Food expense of `2.50` to a copy of the CSV. The new Food total should be `22.50`.
