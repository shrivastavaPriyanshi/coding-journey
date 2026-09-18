import json
from datetime import datetime


FILE_PATH = "data/expenses.json"


def load_expenses():
    try:
        with open(FILE_PATH, "r") as file:
            expenses = json.load(file)
            return expenses

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Warning: The expense file contains invalid data.")
        return []


def save_expenses(expenses):
    with open(FILE_PATH, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    print("\n========== ADD EXPENSE ==========")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if category == "":
        print("Category cannot be empty.")
        return

    if description == "":
        print("Description cannot be empty.")
        return

    if len(expenses) == 0:
        new_id = 1
    else:
        new_id = expenses[-1]["id"] + 1

    current_date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "id": new_id,
        "date": current_date,
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully!")


def view_expenses(expenses):
    print("\n========== ALL EXPENSES ==========")

    if len(expenses) == 0:
        print("No expenses found.")
        return

    print(
        f"{'ID':<5}"
        f"{'Date':<15}"
        f"{'Category':<15}"
        f"{'Amount':<12}"
        f"Description"
    )

    print("-" * 70)

    for expense in expenses:
        formatted_date = datetime.strptime(
            expense["date"], "%Y-%m-%d"
        ).strftime("%d-%m-%Y")

        print(
            f"{expense['id']:<5}"
            f"{formatted_date:<15}"
            f"{expense['category']:<15}"
            f"₹{expense['amount']:<11.2f}"
            f"{expense['description']}"
        )

def search_expenses(expenses):
    print("\n========== SEARCH EXPENSES ==========")

    if len(expenses) == 0:
        print("No expenses available to search.")
        return

    print("Search by:")
    print("1. Category")
    print("2. Date")
    print("3. Description")

    choice = input("\nEnter choice: ").strip()

    matches = []

    if choice == "1":
        category = input("Enter category: ").strip().lower()

        for expense in expenses:
            if expense["category"].lower() == category:
                matches.append(expense)

    elif choice == "2":
        date_input = input("Enter date (DD-MM-YYYY): ").strip()

        try:
            search_date = datetime.strptime(
                date_input, "%d-%m-%Y"
            ).strftime("%Y-%m-%d")

        except ValueError:
            print("Invalid date. Please use DD-MM-YYYY format.")
            return

        for expense in expenses:
            if expense["date"] == search_date:
                matches.append(expense)

    elif choice == "3":
        description = input(
            "Enter description keyword: "
        ).strip().lower()

        for expense in expenses:
            if description in expense["description"].lower():
                matches.append(expense)

    else:
        print("Invalid search option.")
        return

    if len(matches) == 0:
        print("\nNo matching expenses found.")
        return

    print("\nMatching expenses:")
    print(
        f"{'ID':<5}"
        f"{'Date':<15}"
        f"{'Category':<15}"
        f"{'Amount':<12}"
        f"Description"
    )

    print("-" * 70)

    for expense in matches:
        formatted_date = datetime.strptime(
            expense["date"], "%Y-%m-%d"
        ).strftime("%d-%m-%Y")

        print(
            f"{expense['id']:<5}"
            f"{formatted_date:<15}"
            f"{expense['category']:<15}"
            f"₹{expense['amount']:<11.2f}"
            f"{expense['description']}"
        )


def delete_expense(expenses):
    print("\n========== DELETE EXPENSE ==========")

    if len(expenses) == 0:
        print("No expenses available to delete.")
        return

    try:
        expense_id = int(input("Enter expense ID to delete: "))

    except ValueError:
        print("Invalid input. Please enter a valid ID.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            print("\nExpense found:")
            print(f"Date: {expense['date']}")
            print(f"Category: {expense['category']}")
            print(f"Amount: ₹{expense['amount']:.2f}")
            print(f"Description: {expense['description']}")

            confirmation = input(
                "\nAre you sure you want to delete this expense? (y/n): "
            ).strip().lower()

            if confirmation == "y":
                expenses.remove(expense)
                save_expenses(expenses)
                print("\nExpense deleted successfully!")

            else:
                print("\nDelete operation cancelled.")

            return

    print("\nExpense not found.")

def calculate_total(expenses):
    print("\n========== TOTAL SPENDING ==========")

    if len(expenses) == 0:
        print("No expenses available.")
        return

    total = 0

    for expense in expenses:
        total = total + expense["amount"]

    print(f"Total number of expenses: {len(expenses)}")
    print(f"Total spending: ₹{total:.2f}")

def category_summary(expenses):
    print("\n========== CATEGORY SUMMARY ==========")

    if len(expenses) == 0:
        print("No expenses available.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] = (
            category_totals[category] + amount
        )

    sorted_categories = sorted(
        category_totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for category, total in sorted_categories:
        print(f"{category:<15} ₹{total:.2f}")

def monthly_summary(expenses):
    print("\n========== MONTHLY SUMMARY ==========")

    if len(expenses) == 0:
        print("No expenses available.")
        return

    try:
        month = int(input("Enter month (MM): "))
        year = int(input("Enter year (YYYY): "))

        if month < 1 or month > 12:
            print("Invalid month. Please enter a value from 1 to 12.")
            return

        if year < 1:
            print("Invalid year.")
            return

    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return

    total = 0
    count = 0
    category_totals = {}

    for expense in expenses:
        expense_date = datetime.strptime(
            expense["date"], "%Y-%m-%d"
        )

        if expense_date.month == month and expense_date.year == year:
            total = total + expense["amount"]
            count = count + 1

            category = expense["category"]

            if category not in category_totals:
                category_totals[category] = 0

            category_totals[category] = (
                category_totals[category] + expense["amount"]
            )

    month_name = datetime(year, month, 1).strftime("%B")

    print(f"\n========== {month_name.upper()} {year} ==========")

    if count == 0:
        print("No expenses found for this month.")
        return

    print(f"\nNumber of expenses: {count}")
    print(f"Total spending: ₹{total:.2f}")

    print("\nCategory-wise spending:")

    sorted_categories = sorted(
        category_totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for category, amount in sorted_categories:
        print(f"{category:<15} ₹{amount:.2f}")

def display_menu():
    print("\n=================================")
    print("       PERSONAL EXPENSE TRACKER")
    print("=================================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expenses")
    print("4. Delete Expense")
    print("5. Total Spending")
    print("6. Category-wise Summary")
    print("7. Monthly Summary")
    print("8. Exit")


def main():
    expenses = load_expenses()

    while True:
        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            search_expenses(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            calculate_total(expenses)

        elif choice == "6":
            category_summary(expenses)

        elif choice == "7":
            monthly_summary(expenses)

        elif choice == "8":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("\nInvalid choice. Please select an option from 1 to 8.")


if __name__ == "__main__":
    main()