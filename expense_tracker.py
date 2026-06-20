"""
Expense Tracker - Crixsoft Solution Internship Project 2
-------------------------------------------------------
A command-line expense tracker that lets users add and categorize
expenses, then view insights and summaries. Data persists between
runs in a local JSON file (expenses.json).

Usage:
    python expense_tracker.py
"""

import json
import os
from datetime import datetime
from collections import defaultdict

DATA_FILE = "expenses.json"

CATEGORIES = [
    "Food", "Transport", "Housing", "Utilities",
    "Entertainment", "Health", "Shopping", "Other"
]


def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    print("\n-- Add Expense --")
    try:
        amount = float(input("Amount: ").strip())
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    description = input("Description: ").strip() or "N/A"

    print("Categories:", ", ".join(CATEGORIES))
    category = input("Category: ").strip().title()
    if category not in CATEGORIES:
        print(f"  (Not a standard category, adding as '{category}')")

    date_str = input("Date (YYYY-MM-DD, leave blank for today): ").strip()
    if date_str:
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format, using today's date instead.")
            date_str = datetime.today().strftime("%Y-%m-%d")
    else:
        date_str = datetime.today().strftime("%Y-%m-%d")

    expense = {
        "amount": round(amount, 2),
        "description": description,
        "category": category,
        "date": date_str,
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added: {category} - ${amount:.2f} on {date_str}")


def view_expenses(expenses):
    print("\n-- All Expenses --")
    if not expenses:
        print("No expenses recorded yet.")
        return

    sorted_expenses = sorted(expenses, key=lambda e: e["date"])
    for i, e in enumerate(sorted_expenses, 1):
        print(f"{i:>3}. {e['date']} | {e['category']:<12} | "
              f"${e['amount']:>8.2f} | {e['description']}")


def view_summary(expenses):
    print("\n-- Summary --")
    if not expenses:
        print("No expenses recorded yet.")
        return

    total = sum(e["amount"] for e in expenses)
    by_category = defaultdict(float)
    by_month = defaultdict(float)

    for e in expenses:
        by_category[e["category"]] += e["amount"]
        month = e["date"][:7]  # YYYY-MM
        by_month[month] += e["amount"]

    print(f"Total spent: ${total:.2f}\n")

    print("By category:")
    for cat, amt in sorted(by_category.items(), key=lambda x: -x[1]):
        pct = (amt / total) * 100 if total else 0
        bar = "#" * int(pct / 2)
        print(f"  {cat:<14} ${amt:>8.2f} ({pct:5.1f}%) {bar}")

    print("\nBy month:")
    for month, amt in sorted(by_month.items()):
        print(f"  {month}: ${amt:.2f}")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return
    try:
        idx = int(input("\nEnter the number of the expense to delete: ").strip())
        sorted_expenses = sorted(expenses, key=lambda e: e["date"])
        target = sorted_expenses[idx - 1]
        expenses.remove(target)
        save_expenses(expenses)
        print("Deleted.")
    except (ValueError, IndexError):
        print("Invalid selection.")


def print_menu():
    print("\n=== Crixsoft Solution - Expense Tracker ===")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. View summary (by category & month)")
    print("4. Delete an expense")
    print("5. Exit")


def main():
    expenses = load_expenses()

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option, please choose 1-5.")


if __name__ == "__main__":
    main()
