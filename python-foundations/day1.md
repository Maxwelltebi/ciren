# Day 1: Python basics

Today you will write your first programs. You will finish with an expense tracker that runs in the terminal.

| Time | Session |
| --- | --- |
| 8:30 to 9:00 | Check-in, laptop setup, and starting [quiz](quiz.md) |
| 9:00 to 10:45 | [1. Variables, data types, input, and printing](#session-1-variables-data-types-input-and-printing) |
| 11:00 to 12:45 | [2. Conditions and loops](#session-2-conditions-and-loops) |
| 12:45 to 13:45 | Lunch |
| 13:45 to 15:30 | [3. Lists, dictionaries, and functions](#session-3-lists-dictionaries-and-functions) |
| 15:45 to 17:00 | [4. Build: an expense tracker](#session-4-build-an-expense-tracker) |

Type the examples yourself. Do not copy and paste them. You will make mistakes, and fixing them is part of learning.

## Session 1: Variables, data types, input, and printing

**Goal:** write a program that asks a question, does a calculation, and prints the answer.

### Variables

A variable is a name for a value. Python has different types of values.

```python
name = "Ama"        # str: text
age = 20            # int: whole number
balance = 45.50     # float: number with a decimal point
is_student = True   # bool: True or False

print(f"{name} is {age} years old and has GHS {balance:.2f}")
```

The `f` before the quotes lets you put variables inside `{}`. The `:.2f` shows two decimal places.

| Symbol | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` `-` `*` | Add, subtract, multiply | `4 * 5` | `20` |
| `/` | Divide | `7 / 2` | `3.5` |
| `//` | Divide and drop the decimal part | `7 // 2` | `3` |
| `%` | Remainder | `7 % 2` | `1` |

### Input

`input()` always gives you text. Change it to a number before you do math with it.

```python
price = float(input("Price of one item: "))
quantity = int(input("How many? "))
print(f"Total: GHS {price * quantity:.2f}")
```

### Exercises

1. Ask for a person's name and university. Print one sentence that uses both.
2. Ask for the cost of one trip and the number of trips in a week. Print the weekly cost.
3. Remove `float()` and `int()` from the price example and run it. Read the last line of the error message. What does it tell you?
4. Ask for a temperature in Celsius and print it in Fahrenheit. Multiply by 9, divide by 5, then add 32.
5. Three friends share a bill. Ask for the total and print what each person pays.

**Extra:** Ask for a number of minutes and print it as hours and minutes. For example, 135 is 2 hours and 15 minutes.

### Check yourself

- What type of value does `input()` give you?
- What is the difference between `7 / 2` and `7 // 2`?

## Session 2: Conditions and loops

**Goal:** write a program that makes a decision and repeats a task.

### Conditions

A condition lets a program choose what to do. The lines that belong to it start with four spaces.

```python
score = 64

if score >= 70:
    print("Distinction")
elif score >= 50:
    print("Pass")
else:
    print("Try again")
```

Use `==` to check if two values are equal. A single `=` gives a value to a variable. You can join conditions with `and` and `or`.

### Loops

A `for` loop repeats code for each item in a group. `range(1, 6)` gives 1, 2, 3, 4, and 5. It stops before 6.

```python
for number in range(1, 6):
    print(number)
```

A `while` loop repeats code as long as its condition is true.

```python
answer = ""
while answer != "yes":
    answer = input("Ready? ")
```

If a loop never stops, press Ctrl + C in the terminal.

### Exercises

1. Ask for an age. Print whether the person is 18 or older.
2. Print the 7 times table from 1 to 12. Each line should look like `7 x 1 = 7`.
3. Ask for a number. Print whether it is even or odd. Use `%`.
4. Add all the numbers from 1 to 100 with a loop. The answer is 5050.
5. Write a guessing game. Store a secret number and keep asking until the user guesses it. Say "Too high" or "Too low" after each wrong guess.

**Extra:** Count the guesses in your game and print the count at the end.

### Check yourself

- Which numbers does `range(3)` give?
- When would you use `while` in place of `for`?

## Session 3: Lists, dictionaries, and functions

**Goal:** store many values, find the one you need, and reuse code.

### Lists and dictionaries

A list stores values in order. The first item is at position 0.

```python
foods = ["waakye", "kenkey", "banku"]
foods.append("jollof")
print(foods[0])
print(len(foods))
```

A dictionary stores each value under a key.

```python
prices = {"waakye": 20, "kenkey": 10}
prices["banku"] = 25
print(prices["waakye"])
print(prices.get("fufu", "Not found"))

for food, price in prices.items():
    print(f"{food}: GHS {price}")
```

`prices["fufu"]` would stop the program with a `KeyError`. `prices.get("fufu", "Not found")` gives you the second value when the key is missing.

### Functions

A function is a named piece of code that you can use many times. `return` sends a value back.

```python
def total_cost(price, quantity):
    return price * quantity

print(total_cost(20, 3))
```

### Exercises

1. Make a list of five numbers. Add them with a loop, then check your answer with `sum()`.
2. Write a function `average(numbers)` that returns the average of a list.
3. Make a dictionary of three friends and their favorite foods. Ask for a name and print the food. If the name is missing, print "Not found".
4. Write a function `largest(numbers)` that returns the largest number in a list. Do not use `max()`.
5. Write a function `count_words(sentence)` that returns a dictionary with the number of times each word appears. `sentence.split()` gives you a list of words.

**Extra:** Make `average()` return 0 when the list is empty. Why does it fail without this?

### Check yourself

- How do you get the second item in a list?
- What is the difference between `print` and `return`?

## Session 4: Build an expense tracker

**Goal:** use everything from today in one program.

The program shows this menu until the user quits:

```
1. Add an expense
2. Show all expenses
3. Show total by category
4. Quit
```

Build it in this order. Run the program after each step.

1. Create a file named `expense_tracker.py` and make an empty list named `expenses`.
2. Write `add_expense(expenses, category, amount)`. It adds a dictionary such as `{"category": "food", "amount": 20.0}` to the list.
3. Write `total_by_category(expenses)`. It returns a dictionary with the total for each category.
4. Write a `while` loop that shows the menu and reads the user's choice.
5. Connect each choice to the right function.

If you do not know how to begin, open [starter/expense_tracker.py](starter/expense_tracker.py) and fill in the missing parts.

### Test your program

Add these three expenses: food 20, food 5.50, and transport 10. Option 3 should show:

```
food: GHS 25.50
transport: GHS 10.00
```

**You are finished when** your totals match.

## Practice before day 2

Add one feature to your tracker. Mentors will answer questions online during the week.

- Show the largest expense
- Delete an expense
- Warn the user when the total is more than a budget they set

Also install the day 2 packages. Step 5 of the [setup guide](SETUP.md) explains how.
