# Daily Expense Tracker

A simple command-line expense tracker built with Python. Record what you spend each day, check today's expenses, see monthly totals by category, search by category, and delete mistakes. All data is saved in a CSV file (`expenses.csv`), so you can also open it in Excel or Google Sheets.

This is my capstone project for BCA (AI & Data Science).

## Features

- Add an expense with date, category, description and amount
- View all expenses in a neat table with a running total
- View only today's expenses
- Monthly summary showing the total spent in each category
- Search expenses by category
- Delete an expense by its ID (with confirmation)
- Input checks, so a wrong date or amount does not crash the program
- Unit tests for the file handling and core logic

## Built With

- Python 3 (standard library only: `csv`, `os`, `datetime`, `unittest`)
- No external packages to install

## Project Structure

```
daily-expense-tracker/
├── expense_tracker.py         # Main program
├── test_expense_tracker.py    # Unit tests
├── expenses.csv               # Data file (sample entries included)
├── .gitignore                 # Files Git should ignore
└── README.md                  # This file
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/theayushmanjoshi/daily-expense-tracker.git
cd daily-expense-tracker
```

### 2. Run the app

```bash
python expense_tracker.py
```

On some Windows systems, use `py expense_tracker.py` instead.

### 3. Run the tests

```bash
python -m unittest test_expense_tracker -v
```

## Using the App

Main menu:

1. Add an expense
2. View all expenses
3. View today's expenses
4. Monthly summary by category
5. Search expenses by category
6. Delete an expense
7. Exit

On the date prompt, press Enter to use today's date.

## Data Format

Expenses are stored in `expenses.csv`:

| Column      | Description                        | Example              |
|-------------|------------------------------------|----------------------|
| id          | Unique number for each expense     | 3                    |
| date        | Date in YYYY-MM-DD format          | 2026-12-02           |
| category    | One of the predefined categories   | Food                 |
| description | Short note about the expense       | Lunch with friends   |
| amount      | Amount in rupees                   | 250.0                |

The file is saved automatically after every change. If you do not want your personal spending data on GitHub, uncomment the `expenses.csv` line in `.gitignore`.

## Concepts Used

- Functions to keep the code organised
- Lists and dictionaries to store and process data
- File handling with the `csv` module
- Date handling with `datetime`
- Exception handling with `try` / `except`
- A menu loop with `while True` and `break`
- Unit testing with `unittest`

## Future Improvements

- Edit an existing expense
- Monthly budget limit with warnings
- Charts with matplotlib
- Export monthly reports to PDF

## Author

**Ayushman Joshi**
GitHub: [@theayushmanjoshi](https://github.com/theayushmanjoshi)
