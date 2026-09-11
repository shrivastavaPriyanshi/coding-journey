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

        elif choice == "8":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("\nInvalid choice. Please select an option from 1 to 8.")


if __name__ == "__main__":
    main()