"""Answers to the day 1 exercises.

Each answer is a function, so you can read and test one at a time. For example:
    from day1_exercises import weekly_cost
    print(weekly_cost(5, 10))

There are many correct answers. Yours can look different.
"""

# Session 1


def introduce(name, university):
    return f"{name} studies at {university}."


def weekly_cost(trip_cost, trips):
    return trip_cost * trips


# Exercise 3: the error is a TypeError. Both values are text, and Python
# cannot multiply text by text.


def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def share_bill(total, people=3):
    return round(total / people, 2)


def hours_and_minutes(minutes):
    return minutes // 60, minutes % 60


# Session 2


def is_adult(age):
    return age >= 18


def times_table(number):
    for i in range(1, 13):
        print(f"{number} x {i} = {number * i}")


def even_or_odd(number):
    if number % 2 == 0:
        return "even"
    return "odd"


def sum_to(last):
    total = 0
    for number in range(1, last + 1):
        total += number
    return total


def guessing_game(secret):
    guesses = 0
    guess = None
    while guess != secret:
        guess = int(input("Guess: "))
        guesses += 1
        if guess > secret:
            print("Too high")
        elif guess < secret:
            print("Too low")
    print(f"Correct! You used {guesses} guesses.")
    return guesses


# Session 3


def add_all(numbers):
    total = 0
    for number in numbers:
        total += number
    return total


def average(numbers):
    # Without this check, an empty list causes a ZeroDivisionError.
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


def favorite_food(foods, name):
    return foods.get(name, "Not found")


def largest(numbers):
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest


def count_words(sentence):
    counts = {}
    for word in sentence.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


# Practice before day 2. Each expense is a dictionary with "category" and "amount".


def largest_expense(expenses):
    biggest = expenses[0]
    for expense in expenses:
        if expense["amount"] > biggest["amount"]:
            biggest = expense
    return biggest


def delete_expense(expenses, number):
    """Delete an expense by its number in the list, starting from 1."""
    if 1 <= number <= len(expenses):
        return expenses.pop(number - 1)
    return None


def over_budget(expenses, budget):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total > budget
