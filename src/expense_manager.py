from datetime import datetime

from .database import (
    add_expense,
    get_expenses,
    get_expense,
    update_expense,
    delete_expense,
    search_expenses,
    get_expenses_by_category,
    get_expenses_by_date,
    get_category_summary,
    get_total_expenses,
)


def validate_date(date_text):
    """Validate a date in YYYY-MM-DD format."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def get_valid_date():
    """Ask for a date until a valid date is provided."""
    while True:
        date_text = input(
            "Enter date (YYYY-MM-DD) [Press Enter for today]: "
        ).strip()

        if not date_text:
            return datetime.today().strftime("%Y-%m-%d")

        if validate_date(date_text):
            return date_text

        print("Invalid date. Please use YYYY-MM-DD.")


def get_valid_amount():
    """Ask for a valid positive amount."""
    while True:
        amount_text = input("Enter amount: ").strip()

        try:
            amount = float(amount_text)

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            return amount

        except ValueError:
            print("Invalid amount. Please enter a number.")


def create_expense():
    print("\n========== ADD EXPENSE ==========")

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    amount = get_valid_amount()

    description = input("Enter description: ").strip()
    date = get_valid_date()

    expense_id = add_expense(
        date,
        category,
        amount,
        description
    )

    print(f"\nExpense added successfully! ID: {expense_id}")


def display_expenses(expenses=None):
    if expenses is None:
        expenses = get_expenses()

    print("\n==================== EXPENSES ====================")
    print(
        f"{'ID':<5}"
        f"{'Date':<12}"
        f"{'Category':<15}"
        f"{'Amount':>12}    "
        f"Description"
    )
    print("-" * 65)

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        expense_id, date, category, amount, description = expense

        print(
            f"{expense_id:<5}"
            f"{date:<12}"
            f"{category:<15}"
            f"Γé╣{amount:>10.2f}    "
            f"{description or ''}"
        )


def edit_expense():
    print("\n========== EDIT EXPENSE ==========")

    try:
        expense_id = int(input("Enter expense ID: ").strip())
    except ValueError:
        print("Invalid expense ID.")
        return

    expense = get_expense(expense_id)

    if not expense:
        print("Expense not found.")
        return

    _, old_date, old_category, old_amount, old_description = expense

    print("\nPress Enter to keep the existing value.")

    category = input(
        f"Category [{old_category}]: "
    ).strip() or old_category

    amount_text = input(
        f"Amount [{old_amount:.2f}]: "
    ).strip()

    if amount_text:
        try:
            amount = float(amount_text)

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

        except ValueError:
            print("Invalid amount.")
            return
    else:
        amount = old_amount

    description = input(
        f"Description [{old_description or ''}]: "
    ).strip()

    if not description:
        description = old_description

    date_text = input(
        f"Date [{old_date}]: "
    ).strip()

    if date_text:
        if not validate_date(date_text):
            print("Invalid date. Please use YYYY-MM-DD.")
            return

        date = date_text
    else:
        date = old_date

    updated = update_expense(
        expense_id,
        date,
        category,
        amount,
        description
    )

    if updated:
        print("\nExpense updated successfully!")
    else:
        print("\nExpense could not be updated.")


def remove_expense():
    print("\n========== DELETE EXPENSE ==========")

    expenses = get_expenses()

    if not expenses:
        print("No expenses available.")
        return

    display_expenses(expenses)

    try:
        expense_id = int(
            input("\nEnter expense ID to delete: ").strip()
        )
    except ValueError:
        print("Invalid expense ID.")
        return

    expense = get_expense(expense_id)

    if not expense:
        print("Expense not found.")
        return

    confirmation = input(
        f"Delete expense #{expense_id}? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Delete cancelled.")
        return

    deleted = delete_expense(expense_id)

    if deleted:
        print("\nExpense deleted successfully!")
    else:
        print("\nExpense could not be deleted.")


def search():
    print("\n========== SEARCH ==========")

    keyword = input("Enter search keyword: ").strip()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    results = search_expenses(keyword)

    display_expenses(results)


def category_filter():
    print("\n========== CATEGORY FILTER ==========")

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    results = get_expenses_by_category(category)

    display_expenses(results)


def date_filter():
    print("\n========== DATE FILTER ==========")

    date = input("Enter date (YYYY-MM-DD): ").strip()

    if not validate_date(date):
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    results = get_expenses_by_date(date)

    display_expenses(results)


def display_category_summary():
    print("\n====== CATEGORY SUMMARY ======")

    summary = get_category_summary()

    if not summary:
        print("No expenses found.")
        return

    for category, total in summary:
        print(f"{category:<20} Γé╣{total:.2f}")


def display_total():
    total = get_total_expenses()

    print(f"\nTotal spending: Γé╣{total:.2f}")

