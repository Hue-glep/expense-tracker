# Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: Sebastian Paul S. Carlos
# Installment 6 plus saving to expenses.csv, string cleaning and error handling.


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the goodbye message and the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Sebastian Paul S. Carlos  |  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax for a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for one amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        try:
            # float("") and float("abc") both raise ValueError,
            # so blank answers and letters are caught by the same except
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read expenses.csv and return the list of expenses."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue    # a blank line is skipped, never a crash
                parts = line.split(",")
                expenses.append({"item": parts[0],
                                 "amount": float(parts[1]),
                                 "category": parts[2]})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        # first run: no file yet, so start with an empty list
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with every expense in the list."""
    # "w" rewrites the whole file so it always matches the list in memory
    with open("expenses.csv", "w") as file:
        for e in expenses:
            file.write(f"{e['item']},{e['amount']},{e['category']}\n")


def add_expense(expenses):
    """Ask for one expense, add it to the list and save."""
    # commas are removed because the file uses commas between fields
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for e in expenses:
        print(f"  {number}. {e['item']} ({e['category']}):\t${e['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for e in expenses:
        subtotal += e["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")
    if over_budget:
        # left is negative here, so -left is the positive amount over
        print(f"  Over budget by ${-left:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the whole program."""
    print_banner()
    expenses = load_expenses()      # once, before the name question
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    # choice is text on purpose: "7" or "abc" can never crash a comparison
    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice != "4":
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()