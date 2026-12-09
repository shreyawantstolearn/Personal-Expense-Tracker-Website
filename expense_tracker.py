

import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "expenses.json")


# Load previously saved expenses
def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}


# Save the updated expenses
def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


# Add Expense — adapted from your original logic
def add_expense(expenses, category, name, amount):
    category = category.strip()
    name = name.strip()

    if not category or not name:
        return False, "Enter an expense name and category."

    if amount <= 0:
        return False, "Amount must be positive."

    if category not in expenses:
        expenses[category] = {}

    if name in expenses[category]:
        return False, "Expense already exists in this category."

    expenses[category][name] = amount
    return True, "Expense added successfully!"


# Search Expense — adapted from your original loop
def search_expense(expenses, name):
    for category, items in expenses.items():
        if name in items:
            return category, items[name]
    return None


# Delete Expense — adapted from your original logic
def delete_expense(expenses, name):
    for category, items in list(expenses.items()):
        if name in items:
            amount = items[name]
            del items[name]

            if not items:
                del expenses[category]

            return True, f"Deleted {name} (₹{amount})."

    return False, "Expense not found."


# Update Expense — adapted from your original logic
def update_expense(
    expenses, old_name, new_name, new_amount, new_category
):
    new_name = new_name.strip()
    new_category = new_category.strip()

    if not new_name or not new_category:
        return False, "Enter an expense name and category."

    if new_amount <= 0:
        return False, "Amount must be positive."

    old_category = None

    for category, items in expenses.items():
        if old_name in items:
            old_category = category
            break

    if old_category is None:
        return False, "Expense not found."

    if (
        new_category in expenses
        and new_name in expenses[new_category]
        and (new_category, new_name) != (old_category, old_name)
    ):
        return False, "That expense already exists in this category."

    del expenses[old_category][old_name]

    if not expenses[old_category]:
        del expenses[old_category]

    if new_category not in expenses:
        expenses[new_category] = {}

    expenses[new_category][new_name] = new_amount

    return True, "Expense updated successfully!"


# View All Expenses
def view_all_expenses(expenses):
    rows = []

    for category, items in expenses.items():
        for name, amount in items.items():
            rows.append({
                "Category": category,
                "Expense": name,
                "Amount (₹)": amount
            })

    return rows


# Spending Summary — adapted from your original calculation
def spending_summary(expenses):
    summary = {}

    for category, items in expenses.items():
        summary[category] = sum(items.values())

    total = sum(summary.values())
    return summary, total


# Maximum and Minimum Expense
def expense_highlights(expenses):
    all_expenses = []

    for category, items in expenses.items():
        for name, amount in items.items():
            all_expenses.append((category, name, amount))

    if not all_expenses:
        return None, None

    highest = max(all_expenses, key=lambda item: item[2])
    lowest = min(all_expenses, key=lambda item: item[2])

    return highest, lowest
