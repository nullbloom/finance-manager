import csv
import hashlib
import os
from datetime import date
import matplotlib.pyplot as plt

USERS_FILE = "users.csv"
FILE = "transactions.csv"

# ---------- Small helper functions ----------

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

def hash_password(password):
    # Changes the password into a coded text
    return hashlib.sha256(password.encode()).hexdigest()

# ---------- Users ----------

def user_exists(username):
    if not os.path.exists(USERS_FILE):
        return False
    with open(USERS_FILE) as f:
        for row in csv.reader(f):
            if row and row[0] == username:
                return True
    return False

def register():
    username = get_text("Choose a username: ").lower()
    if user_exists(username):
        print("This username is already taken.")
        return None
    password = get_text("Choose a password: ")
    with open(USERS_FILE, "a", newline="") as f:
        csv.writer(f).writerow([username, hash_password(password)])
    print("Account created!")
    return username

def login():
    username = get_text("Username: ").lower()
    password = get_text("Password: ")
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE) as f:
            for row in csv.reader(f):
                if row and row[0] == username and row[1] == hash_password(password):
                    print("Welcome,", username)
                    return username
    print("Wrong username or password.")
    return None

# ---------- Money data (only for the logged-in user) ----------

def read_user_rows(username):
    rows = []
    if not os.path.exists(FILE):
        return rows
    with open(FILE) as f:
        for row in csv.reader(f):
            if len(row) >= 6 and row[5] == username:
                rows.append(row)
    return rows

def add_transaction(kind, username):
    amount = get_amount()
    category = get_text("Category (food, travel, salary, etc): ").lower()
    note = input("Note (optional): ")
    with open(FILE, "a", newline="") as f:
        csv.writer(f).writerow([date.today(), kind, amount, category, note, username])
    print("Saved!")

def view_transactions(username):
    rows = read_user_rows(username)
    if not rows:
        print("Nothing saved yet.")
        return
    print("\nDate | Type | Amount | Category | Note")
    for row in rows:
        print(" | ".join(row[:5]))

def show_balance(username):
    income = 0
    expense = 0
    for row in read_user_rows(username):
        if row[1] == "income":
            income += float(row[2])
        else:
            expense += float(row[2])
    print("Total income:", income)
    print("Total spent:", expense)
    print("Money left:", income - expense)
    if income - expense < 0:
        print("Warning: you spent more than you earned!")

def show_chart(username):
    totals = {}
    for row in read_user_rows(username):
        if row[1] == "expense":
            totals[row[3]] = totals.get(row[3], 0) + float(row[2])
    if not totals:
        print("No expenses to show.")
        return
    plt.pie(totals.values(), labels=totals.keys(), autopct="%1.1f%%")
    plt.title("Spending by category - " + username)
    plt.savefig("chart_" + username + ".png")
    plt.show()

# ---------- Menus ----------

def user_menu(username):
    while True:
        print("\n--- Hello,", username, "---")
        print("1. Add expense")
        print("2. Add income")
        print("3. View all")
        print("4. Show balance")
        print("5. Show chart")
        print("6. Logout")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_transaction("expense", username)
        elif choice == "2":
            add_transaction("income", username)
        elif choice == "3":
            view_transactions(username)
        elif choice == "4":
            show_balance(username)
        elif choice == "5":
            show_chart(username)
        elif choice == "6":
            print("Logged out.")
            return
        else:
            print("Wrong choice. Please type 1 to 6.")

while True:
    print("\n=== Personal Finance Manager ===")
    print("1. Register")
    print("2. Login")
    print("3. Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        user = register()
        if user:
            user_menu(user)
    elif choice == "2":
        user = login()
        if user:
            user_menu(user)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Wrong choice. Please type 1 to 3.")