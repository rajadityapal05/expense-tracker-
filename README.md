# Expense Tracker

A command-line personal expense management application built with **Python** and **SQLite**. It helps users record, review, update, search, and summarize everyday expenses through a simple menu-driven interface.

## Features

- Add, view, edit, and delete expenses
- Search expenses by category or description
- Filter expenses by category or date
- View category-wise spending summaries
- Calculate total spending
- Validate dates and amounts before saving
- Store expense records persistently in a local SQLite database

## Tech Stack

- Python 3
- SQLite (Python `sqlite3` module)
- Python standard library
- `unittest` for testing

**No third-party Python packages are required.**

## Project Structure

```text
expense-tracker/
├── data/
│   └── .gitkeep
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── expense_manager.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── test_database.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/rajadityapal05/expense-tracker-/
cd expense-tracker-
```

### 2. Check Python

Python 3.8 or later is recommended. Confirm that Python is installed:

```bash
python --version
```

### 3. Run the application

From the project root directory, run:

```bash
python -m src.main
```

The application creates the `data/expenses.db` SQLite database and its expenses table automatically when it starts. Your expense records remain in that local database between runs.

## Using the Application

Choose an option from the menu:

| Option | Action |
|---|---|
| 1 | Add an expense |
| 2 | View all expenses |
| 3 | Edit an expense |
| 4 | Delete an expense |
| 5 | Search expenses |
| 6 | Filter by category |
| 7 | Filter by date |
| 8 | View category summary |
| 9 | Show total spending |
| 10 | Exit |

Enter dates in `YYYY-MM-DD` format and provide a positive amount when adding or editing an expense.

## Run Tests

From the repository root, run the unit tests with:

```bash
python -m unittest discover -s tests -v
```

The current test suite checks that the SQLite database and expenses table are initialized correctly.

## Database

The application uses a local SQLite database at `data/expenses.db`. The database file is generated automatically and is excluded from Git by `.gitignore`, so personal expense data is not committed to the repository.

Each expense stores:
- An automatically generated ID
- Date
- Category
- Amount
- Optional description

## Future Improvements

- Monthly and yearly expense reports
- Export expenses to CSV
- Budget limits and alerts
- Visual spending charts
- More comprehensive unit tests for expense operations

## Author

**Raj Aditya Pal**

GitHub: [@rajadityapal05](https://github.com/rajadityapal05)
