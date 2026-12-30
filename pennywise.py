import csv
import json
import os
from datetime import date
import matplotlib.pyplot as plt

FILE_NAME = "expenses.json"
CSV_FILE = "expenses.csv"
budget_limit = 50000.0

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    item = input("What did you spend on? ").strip().lower()
    category = input("Enter Category (food, clothes, etc.): ").strip().lower()

    try:
        amount = float(input("Enter Amount(₹): "))
    except ValueError:
        print("Oops! Please enter a valid number for the amount.")
        return

    expense = {
        "date": date.today().isoformat(),
        "item": item,
        "category": category,
        "amount": amount
    }
    
    expenses.append(expense)
    save_expenses(expenses)
    
    print(f"Saved: {item} (₹{amount})")

def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses yet! Add one first.")
        return

    print("\nYour expenses so far:")
    for i, e in enumerate(expenses, start=1):
        entry_date = e.get("date", "No date")
        print(f"{i}. [{entry_date} {e['item']} | {e['category']} | ₹{e['amount']}]")

def view_summary(expenses):
    if not expenses:
        print("\nNo expenses yet! Add one first.")
        return

    total = 0
    category_totals = {}

    for e in expenses:
        total += e["amount"]
        cat = e["category"]
        category_totals[cat] = category_totals.get(cat, 0) + e["amount"]

    biggest_cat = max(category_totals, key=category_totals.get)

    print("\n ---PENNYWISE SUMMARY ---")
    print(f"Total spent: ₹{total}")
    print(f"Biggest category: {biggest_cat} (₹{category_totals[biggest_cat]})")

    if total > budget_limit:
        print(f"WARNING: Over budget by ₹{total - budget_limit}")
    else:
        print(f"Safe Zone! ₹{budget_limit - total} left in your budget.")

def delete_expense(expenses):
    if not expenses:
        print("\nNothing to delete yet!")
        return
    
    view_expenses(expenses)

    try:
        num = int(input("Enter number to delete: "))
    except ValueError:
        print("Oops! Please enter a valid number.")
        return
    
    if 1 <= num <= len(expenses):
        removed = expenses.pop(num - 1)
        save_expenses(expenses)
        print(f"Deleted: {removed['item']} (₹{removed['amount']})")
    else:
        print("That number isn't on the list.")

def filter_by_month(expenses):
    if not expenses:
        print("\nNo expenses yet! Add one first.")
        return

    month = input("Enter month (YYYY-MM), e.g. 2026-12").strip()
    matches = [e for e in expenses if e.get("date", "").startswith(month)]

    if not matches:
        print(f"\nNo expenses found for {month}")
        return

    month_total = sum(e["amount"] for e in matches)
    print(f"--- Expenses for {month} ---")
    for e in matches:
        print(f"[{e['date']}] {e['item']} | {e['category']} | ₹{e['amount']}")
    print(f"Total for {month}: ₹{month_total}")

def export_to_csv(expenses):
    if not expenses:
        print("\nNo expenses to export yet!")
        return

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "item", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)

        print(f"\nExported {len(expenses)} expenses to {CSV_FILE}! Double click to open in excel.")

def plot_category_chart(expenses):
    if not expenses:
        print("\nNo expenses to plot yet! Add one first")
        return

    category_totals = {}
    for e in expenses:
        cat = e["category"]
        category_totals[cat] = category_totals.get(cat, 0) + e["amount"]

    categories = list(category_totals.keys())
    totals = list(category_totals.values())

    plt.figure(figsize=(8, 5))
    plt.bar(categories, totals, color="#4C78A8")
    plt.title("PennyWise Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount Spent (₹)")
    plt.tight_layout()
    plt.show()

def main():
    expenses = load_expenses()
    while True:
        print("\n--- PENNYWISE MENU ---")
        print("1. Add an expense")
        print("2. View all expenses")
        print("3. View summary")
        print("4. Delete an expense")
        print("5. Filter by month")
        print("6. Export to CSV (Excel)")
        print("7. View spending chart")
        print("8. Exit")

        choice = input("Pick an option (1 - 8): ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
           filter_by_month(expenses)
        elif choice == "6":
            export_to_csv(expenses)
        elif choice == "7":
            plot_category_chart(expenses)
        elif choice == "8":
            print("Goodbye! Happy saving.")
            break
        else:
            print("Please enter a number from 1 to 8.")

if __name__ == "__main__":
    main()