"""
Daily Expense Tracker
---------------------
A command-line app to record, view, search and summarise daily expenses.
All data is stored in expenses.csv, in the same folder as this file.

Author: Ayushman Joshi
Run with:  python expense_tracker.py
"""

import csv
import math
import os
from datetime import date, datetime

# ----------------------------------------------------------------------
# Settings
# ----------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "expenses.csv")
FIELDNAMES = ["id", "date", "category", "description", "amount"]
CATEGORIES = [
    "Food",
    "Travel",
    "Bills",
    "Shopping",
    "Entertainment",
    "Health",
    "Education",
    "Other",
]


# ----------------------------------------------------------------------
# File handling (reading and writing the CSV file)
# ----------------------------------------------------------------------
def ensure_data_file():
    """Create the CSV file with a header row if it does not exist yet."""
    if not os.path.exists(DATA_FILE):
        save_expenses([])


def load_expenses():
    """Read every expense from the CSV file and return them as a list of dictionaries."""
    ensure_data_file()
    expenses = []
    with open(DATA_FILE, "r", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            expenses.append({
                "id": int(row["id"]),
                "date": row["date"],
                "category": row["category"],
                "description": row["description"],
                "amount": float(row["amount"]),
            })
    return expenses


def save_expenses(expenses):
    """Overwrite the CSV file with the given list of expenses."""
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES, lineterminator="\n")
        writer.writeheader()
        writer.writerows(expenses)


# ----------------------------------------------------------------------
# Helper functions
# ----------------------------------------------------------------------
def next_id(expenses):
    """Return an ID that is one bigger than the largest existing ID."""
    return max((e["id"] for e in expenses), default=0) + 1


def ask_date():
    """Ask for a date in YYYY-MM-DD format. Pressing Enter uses today's date."""
    while True:
        text = input("Date (YYYY-MM-DD, press Enter for today): ").strip()
        if text == "":
            return date.today().isoformat()
        try:
            return datetime.strptime(text, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("  Invalid date. Please use the format YYYY-MM-DD, e.g. 2026-12-05.")


def ask_amount():
    """Ask for a positive amount in rupees and return it rounded to 2 decimals."""
    while True:
        text = input("Amount (Rs): ").strip()
        try:
            amount = float(text)
        except ValueError:
            print("  Please enter a number, e.g. 250 or 99.50.")
            continue
        if not math.isfinite(amount) or amount <= 0:
            print("  The amount must be a positive number, e.g. 250 or 99.50.")
            continue
        return round(amount, 2)


def ask_category():
    """Show the category list and return the category the user chooses."""
    print("Categories:")
    for number, name in enumerate(CATEGORIES, start=1):
        print(f"  {number}. {name}")
    while True:
        choice = input("Choose a category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print(f"  Please enter a number between 1 and {len(CATEGORIES)}.")


def print_expenses(expenses):
    """Print a neat table of expenses with a total at the bottom."""
    if not expenses:
        print("\nNo expenses to show.")
        return

    line = "-" * 66
    print(f"\n{'ID':<5}{'Date':<12}{'Category':<15}{'Amount (Rs)':>12}  Description")
    print(line)
    for e in expenses:
        print(f"{e['id']:<5}{e['date']:<12}{e['category']:<15}{e['amount']:>12.2f}  {e['description']}")
    print(line)
    total = sum(e["amount"] for e in expenses)
    print(f"{'Total':<32}{total:>12.2f}")


# ----------------------------------------------------------------------
# Menu actions
# ----------------------------------------------------------------------
def add_expense():
    """Ask the user for the details of one expense and save it."""
    print("\n--- Add a new expense ---")
    expense_date = ask_date()
    category = ask_category()
    description = input("Description (e.g. lunch with friends): ").strip() or "-"
    amount = ask_amount()

    expenses = load_expenses()
    new_expense = {
        "id": next_id(expenses),
        "date": expense_date,
        "category": category,
        "description": description,
        "amount": amount,
    }
    expenses.append(new_expense)
    save_expenses(expenses)
    print(f"Saved! Expense #{new_expense['id']}: Rs {amount:.2f} on {category}.")


def view_all_expenses():
    """Show every expense recorded so far."""
    print_expenses(load_expenses())


def view_todays_expenses():
    """Show only the expenses dated today."""
    today = date.today().isoformat()
    todays = [e for e in load_expenses() if e["date"] == today]
    print(f"\nExpenses for today ({today}):")
    print_expenses(todays)


def monthly_summary():
    """Show how much was spent in each category during one month."""
    text = input("Month (YYYY-MM, press Enter for this month): ").strip()
    if text == "":
        text = date.today().strftime("%Y-%m")
    try:
        datetime.strptime(text, "%Y-%m")
    except ValueError:
        print("  Invalid month. Use the format YYYY-MM, e.g. 2026-12.")
        return

    month_expenses = [e for e in load_expenses() if e["date"].startswith(text)]
    if not month_expenses:
        print(f"\nNo expenses recorded for {text}.")
        return

    # Add up the amounts for each category
    totals = {}
    for e in month_expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    print(f"\nMonthly summary for {text}")
    print("-" * 40)
    # Biggest spending category first
    for category, amount in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        print(f"{category:<22}{amount:>14.2f}")
    print("-" * 40)
    print(f"{'Total':<22}{sum(totals.values()):>14.2f}")
    print(f"Number of expenses: {len(month_expenses)}")
    print(f"Biggest single expense: Rs {max(e['amount'] for e in month_expenses):.2f}")


def search_by_category():
    """Show all expenses that belong to one category."""
    category = ask_category()
    matches = [e for e in load_expenses() if e["category"] == category]
    print(f"\nExpenses in '{category}':")
    print_expenses(matches)


def delete_expense():
    """Delete one expense by its ID, after asking for confirmation."""
    expenses = load_expenses()
    if not expenses:
        print("\nNothing to delete yet.")
        return

    print_expenses(expenses)
    text = input("Enter the ID to delete (press Enter to cancel): ").strip()
    if text == "":
        print("Cancelled.")
        return
    if not text.isdigit():
        print("  IDs are numbers. Nothing was deleted.")
        return

    target_id = int(text)
    remaining = [e for e in expenses if e["id"] != target_id]
    if len(remaining) == len(expenses):
        print(f"  No expense found with ID {target_id}.")
        return

    confirm = input(f"Delete expense #{target_id}? (y/n): ").strip().lower()
    if confirm == "y":
        save_expenses(remaining)
        print(f"Expense #{target_id} deleted.")
    else:
        print("Deletion cancelled.")


# ----------------------------------------------------------------------
# Main program
# ----------------------------------------------------------------------
MENU = """
==========================================
           DAILY EXPENSE TRACKER
==========================================
  1. Add an expense
  2. View all expenses
  3. View today's expenses
  4. Monthly summary by category
  5. Search expenses by category
  6. Delete an expense
  7. Exit
"""


def main():
    """Show the menu again and again until the user chooses Exit."""
    ensure_data_file()
    actions = {
        "1": add_expense,
        "2": view_all_expenses,
        "3": view_todays_expenses,
        "4": monthly_summary,
        "5": search_by_category,
        "6": delete_expense,
    }

    try:
        while True:
            print(MENU)
            choice = input("Choose an option (1-7): ").strip()
            if choice == "7":
                print("Goodbye! Keep tracking those expenses.")
                break
            action = actions.get(choice)
            if action is None:
                print("  Invalid option. Please enter a number from 1 to 7.")
                continue
            action()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped. Your data is already saved.")


if __name__ == "__main__":
    main()
