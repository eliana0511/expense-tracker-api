import os
from datetime import date

DATA_FILE = "expenses.txt"


def load_expenses():
    expenses = []

    if not os.path.exists(DATA_FILE):
        return expenses

    with open(DATA_FILE, "r") as file:
        for line in file:
            date_val, name, category, amount = line.strip().split(",")
            expenses.append({
                "date": date_val,
                "name": name,
                "category": category,
                "amount": float(amount)
            })

    return expenses


def add_expense(expense: dict):
    today = date.today().isoformat()

    entry = f"{today},{expense['name']},{expense['category']},{expense['amount']}\n"

    with open(DATA_FILE, "a") as file:
        file.write(entry)

    return {"status": "expense added", "expense": expense}


def delete_expense(index: int):
    expenses = load_expenses()

    if index < 0 or index >= len(expenses):
        return {"error": "Invalid index"}

    removed = expenses.pop(index)

    with open(DATA_FILE, "w") as file:
        for e in expenses:
            file.write(f"{e['date']},{e['name']},{e['category']},{e['amount']}\n")

    return {"status": "expense deleted", "removed": removed}
