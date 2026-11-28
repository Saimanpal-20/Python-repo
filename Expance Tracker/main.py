import json
import os
from datetime import datetime

# File to store expenses
FILE_NAME = "expenses.json"

# Load expenses from file
def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Save expenses to file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense(expenses):
    print("\n========== ADD EXPENSE ==========")

    title = input("Enter expense name: ").strip()
    if not title:
        print("Expense name cannot be empty.")
        return

    category = input("Enter category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    try:
        amount = float(input("Enter amount (₹): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    expense = {
        "id": len(expenses) + 1,
        "title": title,
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully!")


# View all expenses
def view_expenses(expenses):
    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No expenses found.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense {index}")
        print("-------------------------")
        print(f"Name     : {expense['title']}")
        print(f"Category : {expense['category']}")
        print(f"Amount   : ₹{expense['amount']:.2f}")
        print(f"Date     : {expense['date']}")


# Calculate total expenses
def show_total(expenses):
    print("\n========== TOTAL EXPENSE ==========")

    if not expenses:
        print("No expenses to calculate.")
        return

    total = sum(expense["amount"] for expense in expenses)

    print(f"Total Expenses: ₹{total:.2f}")
    print(f"Number of Expenses: {len(expenses)}")


# Show expenses by category
def category_summary(expenses):
    print("\n========== CATEGORY SUMMARY ==========")

    if not expenses:
        print("No expenses found.")
        return

    categories = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    for category, total in categories.items():
        print(f"{category}: ₹{total:.2f}")


# Delete an expense
def delete_expense(expenses):
    print("\n========== DELETE EXPENSE ==========")

    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses(expenses)

    try:
        choice = int(input("\nEnter expense number to delete: "))

        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)

            print(f"\n{removed['title']} deleted successfully!")
        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")


# Main application
def main():
    expenses = load_expenses()

    while True:
        print("\n================================")
        print("       EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Total Expenses")
        print("4. Category Summary")
        print("5. Delete Expense")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_total(expenses)

        elif choice == "4":
            category_summary(expenses)

        elif choice == "5":
            delete_expense(expenses)

        elif choice == "6":
            print("\nThank you for using Expense Tracker!")
            print("Your expenses have been saved.")
            break

        else:
            print("\nInvalid choice. Please select 1-6.")


# Run application
if __name__ == "__main__":
    main()
