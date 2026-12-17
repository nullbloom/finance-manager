import csv
from datetime import date
import matplotlib.pyplot as plt

FILE = "transactions.csv"

def get_amount():
    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Please enter a number more than 0.")
                continue
            return amount
        except ValueError:
            print("Wrong input. Please type a number, like 250.")

def get_text(message):
    while True:
        text = input(message).strip()
        if text:
            return text
        print("This cannot be empty.")

def add_transaction(kind):
    amount = get_amount()
    category = get_text("Category (food, travel, salary, etc): ").lower()
    note = input("Note (optional): ")
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date.today(), kind, amount, category, note])
    print("Saved!")

def view_transactions():
    try:
        with open(FILE) as f:
            rows = list(csv.reader(f))
    except FileNotFoundError:
        print("Nothing saved yet.")
        return
    if not rows:
        print("Nothing saved yet.")
        return
    print("\nDate | Type | Amount | Category | Note")
    for row in rows:
        print(" | ".join(row))

def show_balance():
    income = 0
    expense = 0
    try:
        with open(FILE) as f:
            for row in csv.reader(f):
                if row[1] == "income":
                    income += float(row[2])
                else:
                    expense += float(row[2])
    except FileNotFoundError:
        pass
    print("Total income:", income)
    print("Total spent:", expense)
    print("Money left:", income - expense)
    if income - expense < 0:
        print("Warning: you spent more than you earned!")

def show_chart():
    totals = {}
    try:
        with open(FILE) as f:
            for row in csv.reader(f):
                if row[1] == "expense":
                    category = row[3]
                    totals[category] = totals.get(category, 0) + float(row[2])
    except FileNotFoundError:
        print("Nothing saved yet.")
        return

    if not totals:
        print("No expenses to show.")
        return

    plt.pie(totals.values(), labels=totals.keys(), autopct="%1.1f%%")
    plt.title("Spending by category")
    plt.savefig("chart.png")
    plt.show()

while True:
    print("\n1. Add expense")
    print("2. Add income")
    print("3. View all")
    print("4. Show balance")
    print("5. Show chart")
    print("6. Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        add_transaction("expense")
    elif choice == "2":
        add_transaction("income")
    elif choice == "3":
        view_transactions()
    elif choice == "4":
        show_balance()
    elif choice == "5":
        show_chart()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Wrong choice. Please type 1 to 6.")