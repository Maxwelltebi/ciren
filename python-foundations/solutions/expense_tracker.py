"""Day 1 project: an expense tracker that runs in the terminal."""


def add_expense(expenses, category, amount):
    expenses.append({"category": category, "amount": amount})


def total_by_category(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    return totals


def main():
    expenses = []

    while True:
        print("\n1. Add an expense")
        print("2. Show all expenses")
        print("3. Show total by category")
        print("4. Quit")
        choice = input("Choose 1 to 4: ").strip()

        if choice == "1":
            category = input("Category: ").strip().lower()
            try:
                amount = float(input("Amount in GHS: "))
            except ValueError:
                print("Please enter a number, such as 12.50")
                continue
            add_expense(expenses, category, amount)
        elif choice == "2":
            for expense in expenses:
                print(f"{expense['category']}: GHS {expense['amount']:.2f}")
        elif choice == "3":
            for category, total in total_by_category(expenses).items():
                print(f"{category}: GHS {total:.2f}")
        elif choice == "4":
            break
        else:
            print("Please choose 1, 2, 3, or 4")


if __name__ == "__main__":
    main()
