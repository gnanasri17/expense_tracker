import matplotlib.pyplot as plt
from collections import defaultdict


def show_menu():
    print("\n===== Expense Analyzer Menu =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Category-wise Summary")
    print("4. Monthly Report (Chart)")
    print("5. Exit")


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food/Transport/etc): ")
    amount = input("Enter amount: ")

    with open("expenses.txt", "a") as file:
        file.write(f"{date},{category},{amount}\n")

    print("Expense added successfully!")


def view_expenses():
    print("\n----- All Expenses -----")

    try:
        with open("expenses.txt", "r") as file:
            lines = file.readlines()

            if not lines:
                print("No expenses recorded yet.")
                return

            for line in lines:
                date, category, amount = line.strip().split(",")
                print(f"Date: {date} | Category: {category} | Amount: ₹{amount}")

    except FileNotFoundError:
        print("Expense file not found.")


def category_summary():
    summary = {}

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                date, category, amount = line.strip().split(",")
                amount = float(amount)

                if category in summary:
                    summary[category] += amount
                else:
                    summary[category] = amount

        print("\n----- Category-wise Expense Summary -----")
        for category, total in summary.items():
            print(f"{category} : ₹{total}")

    except FileNotFoundError:
        print("Expense file not found.")


def monthly_report():
    month = input("Enter month (YYYY-MM): ")
    monthly_data = defaultdict(float)

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                date, category, amount = line.strip().split(",")
                amount = float(amount)

                if date.startswith(month):
                    monthly_data[category] += amount

        if not monthly_data:
            print("No expenses found for this month.")
            return

        print(f"\n----- Monthly Report for {month} -----")
        for category, total in monthly_data.items():
            print(f"{category} : ₹{total}")

        # Chart
        categories = list(monthly_data.keys())
        amounts = list(monthly_data.values())

        plt.figure()
        plt.bar(categories, amounts)
        plt.xlabel("Category")
        plt.ylabel("Amount (₹)")
        plt.title(f"Expense Report - {month}")
        plt.show()

    except FileNotFoundError:
        print("Expense file not found.")


while True:
    show_menu()
    choice = input("Enter your choice (1/2/3/4/5): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        category_summary()
    elif choice == "4":
        monthly_report()
    elif choice == "5":
        print("Exiting Application.")
        break
    else:
        print("Invalid choice. Please try again.")
