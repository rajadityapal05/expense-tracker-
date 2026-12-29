import sqlite3
from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DB_PATH = BASE_DIR / "data" / "expenses.db"


def get_connection():
    """Create and return a SQLite database connection."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    """Create the expenses table if it does not already exist."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount >= 0),
            description TEXT
        )
    """)

    connection.commit()
    connection.close()


def add_expense(date, category, amount, description):
    """Add a new expense to the database."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO expenses (date, category, amount, description)
        VALUES (?, ?, ?, ?)
    """, (date, category, amount, description))

    connection.commit()

    expense_id = cursor.lastrowid

    connection.close()

    return expense_id


def get_expenses():
    """Return all expenses."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, date, category, amount, description
        FROM expenses
        ORDER BY date DESC, id DESC
    """)

    expenses = cursor.fetchall()

    connection.close()

    return expenses


def get_expense(expense_id):
    """Return one expense by ID."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, date, category, amount, description
        FROM expenses
        WHERE id = ?
    """, (expense_id,))

    expense = cursor.fetchone()

    connection.close()

    return expense


def update_expense(expense_id, date, category, amount, description):
    """Update an existing expense."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE expenses
        SET date = ?,
            category = ?,
            amount = ?,
            description = ?
        WHERE id = ?
    """, (date, category, amount, description, expense_id))

    connection.commit()

    updated = cursor.rowcount

    connection.close()

    return updated


def delete_expense(expense_id):
    """Delete an expense by ID."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()

    deleted = cursor.rowcount

    connection.close()

    return deleted


def search_expenses(keyword):
    """Search expenses by category or description."""
    connection = get_connection()

    cursor = connection.cursor()

    keyword = f"%{keyword}%"

    cursor.execute("""
        SELECT id, date, category, amount, description
        FROM expenses
        WHERE category LIKE ?
           OR description LIKE ?
        ORDER BY date DESC, id DESC
    """, (keyword, keyword))

    expenses = cursor.fetchall()

    connection.close()

    return expenses


def get_expenses_by_category(category):
    """Return expenses belonging to a category."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, date, category, amount, description
        FROM expenses
        WHERE LOWER(category) = LOWER(?)
        ORDER BY date DESC, id DESC
    """, (category,))

    expenses = cursor.fetchall()

    connection.close()

    return expenses


def get_expenses_by_date(date):
    """Return expenses for a specific date."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, date, category, amount, description
        FROM expenses
        WHERE date = ?
        ORDER BY id DESC
    """, (date,))

    expenses = cursor.fetchall()

    connection.close()

    return expenses


def get_category_summary():
    """Return total spending grouped by category."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """)

    summary = cursor.fetchall()

    connection.close()

    return summary


def get_total_expenses():
    """Return total spending."""
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM expenses
    """)

    total = cursor.fetchone()[0]

    connection.close()

    return total
