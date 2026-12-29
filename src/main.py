from .database import initialize_database

from .expense_manager import (
    create_expense,
    display_expenses,
    edit_expense,
    remove_expense,
    search,
    category_filter,
    date_filter,
    display_category_summary,
    display_total
)


def main():
    initialize_database()

    while True:
        print("\n================================")
        print("        EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Edit Expense")
        print("4. Delete Expense")
        print("5. Search Expenses")
        print("6. Filter by Category")
        print("7. Filter by Date")
        print("8. Category Summary")
        print("9. Show Total")
        print("10. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            create_expense()

        elif choice == "2":
            display_expenses()

        elif choice == "3":
            edit_expense()

        elif choice == "4":
            remove_expense()

        elif choice == "5":
            search()

        elif choice == "6":
            category_filter()

        elif choice == "7":
            date_filter()

        elif choice == "8":
            display_category_summary()

        elif choice == "9":
            display_total()

        elif choice == "10":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid option. Please try again.")


if __name__ == "__main__":
    main()


