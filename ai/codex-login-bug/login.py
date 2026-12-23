"""Account lookup only. Fictional ASCII addresses, no credentials or sessions."""
import sys


def register(accounts, email, account_id):
    key = email.strip()
    if key in accounts:
        raise ValueError("Already registered")
    accounts[key] = account_id


def lookup(accounts, email):
    return accounts.get(email.strip())


if __name__ == "__main__":
    accounts = {}
    register(accounts, "maya@example.test", "Maya")
    register(accounts, "Sam@example.test", "Sam")
    for address in sys.argv[1:]:
        result = lookup(accounts, address)
        print(f"{address} -> {result or 'No match'}")
