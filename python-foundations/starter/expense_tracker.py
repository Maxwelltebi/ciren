"""Day 1 project: fill in each part marked TODO. Run the program after each step."""


def add_expense(expenses, category, amount):
    # TODO: add a dictionary with "category" and "amount" to the list
    pass


def total_by_category(expenses):
    totals = {}
    # TODO: loop over expenses and add each amount to its category
    return totals


def main():
    expenses = []

    while True:
        print("\n1. Add an expense")
        print("2. Show all expenses")
        print("3. Show total by category")
        print("4. Quit")
        choice = input("Choose 1 to 4: ").strip()

        if choice == "4":
            break
        # TODO: handle choices 1, 2, and 3
        print("This choice does not work yet")


if __name__ == "__main__":
    main()
