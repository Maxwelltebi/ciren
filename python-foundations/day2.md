# Day 2: Working with data

Today you will read a file of market prices, clean it, make a chart, and publish your work online.

| Time | Session |
| --- | --- |
| 8:30 to 9:00 | Check-in and review of the practice task |
| 9:00 to 10:45 | [1. Files, CSV data, and errors](#session-1-files-csv-data-and-errors) |
| 11:00 to 12:45 | [2. Packages and pandas](#session-2-packages-and-pandas) |
| 12:45 to 13:45 | Lunch. Create your free account at https://github.com if you do not have one. |
| 13:45 to 15:30 | [3. Charts with matplotlib](#session-3-charts-with-matplotlib) |
| 15:45 to 17:00 | [4. Build, publish, and take the quiz](#session-4-build-and-publish) |

Save your programs in the `python-foundations` folder so that Python can find `data/market_prices.csv`.

**The prices in this file are made up for teaching.** They do not describe real markets.

## Session 1: Files, CSV data, and errors

**Goal:** read a data file and keep the program running when some data is missing.

### Reading a CSV file

A CSV file is a table saved as text. Each line is a row, and commas separate the columns.

```python
import csv

with open("data/market_prices.csv", newline="") as file:
    rows = list(csv.DictReader(file))

print(len(rows))
print(rows[0])
```

Each row is a dictionary. Every value is text, including the prices.

### Handling errors

Some prices in this file are blank. `float("")` causes a `ValueError` and stops the program. Use `try` and `except` to handle it.

```python
total = 0
count = 0

for row in rows:
    try:
        total += float(row["price_ghs"])
        count += 1
    except ValueError:
        print("No price for", row["item"], "at", row["market"])

print(f"Average price: GHS {total / count:.2f}")
```

Name the error you expect. If you write `except:` alone, you can hide other mistakes in your code.

### Exercises

1. Print every row where the market is Makola.
2. Count the rows for each market. Use a dictionary.
3. Find the highest price in the file. Print its item, market, and week.
4. Change the file name to one that does not exist. Handle the `FileNotFoundError` with a clear message.
5. Write a function `to_number(text)` that returns a `float`, or `None` if the text is not a number.

**Extra:** Save your day 1 expenses to a CSV file with `csv.DictWriter`.

### Check yourself

- Why do we need `float()` after reading a CSV file?
- What does `except ValueError` do?

## Session 2: Packages and pandas

**Goal:** clean a table of data and use it to answer a question.

### Installing a package

People share Python packages on PyPI (https://pypi.org). You install them with `pip` in the terminal.

```
python -m pip install pandas matplotlib
```

### Reading and checking data

pandas reads the whole table in one line. Always check your data before you use it.

```python
import pandas as pd

prices = pd.read_csv("data/market_prices.csv")
print(prices.head())
print(prices.isna().sum())
print(prices.duplicated().sum())
```

`isna().sum()` counts the blank values in each column. `duplicated().sum()` counts the repeated rows.

### Cleaning and grouping

Remove repeated rows and rows with no price. Then group the rows to answer a question.

```python
clean = prices.drop_duplicates().dropna(subset=["price_ghs"])

rice = clean[clean["item"] == "rice"]
print(rice)

print(clean.groupby("item")["price_ghs"].mean().round(2))
```

### Exercises

1. How many rows did cleaning remove? Why was each one removed?
2. Find the average price of tomatoes at each market.
3. Which market has the lowest average price for gari?
4. Sort the clean data from the highest price to the lowest. Use `sort_values`.
5. Save the clean data to a new file with `clean.to_csv("clean_prices.csv", index=False)`. Open the file to check it.

**Extra:** Compare the average price of rice in week 1 and week 2. Then look at which markets have a price in each week. Is the comparison fair?

### Check yourself

- Why do we remove repeated rows before we calculate an average?
- What does `groupby("market")` do?

## Session 3: Charts with matplotlib

**Goal:** make a chart that another person can understand, and explain it.

### A bar chart

```python
import matplotlib.pyplot as plt

tomatoes = clean[clean["item"] == "tomatoes"]
averages = tomatoes.groupby("market")["price_ghs"].mean().sort_values()

plt.figure()
plt.bar(averages.index, averages.values)
plt.title("Average price of tomatoes by market")
plt.ylabel("Price per bowl (GHS)")
plt.savefig("tomatoes.png")
plt.show()
```

### A good chart

- The title says what the chart shows.
- The axis label gives the unit.
- The bars start at zero. If they do not, small differences look large.
- The bars are in an order that helps the reader, such as lowest to highest.

### Exercises

1. Make the same chart for a different item.
2. Write one sentence that says what your chart shows. Include a number.
3. Make a bar chart of the average price of each item across all markets.
4. Change the chart to horizontal bars with `plt.barh`. Which one is easier to read?
5. Explain to another student why this chart cannot tell you about real market prices.

**Extra:** Show week 1 and week 2 side by side for gari. Try `pivot_table` and then `.plot.bar()`.

### Check yourself

- Name two things every chart needs.
- Why should bars start at zero?

## Session 4: Build and publish

**Goal:** finish a complete program and share it with a link.

Write a program named `market_prices.py` that:

1. Reads the CSV file
2. Removes repeated rows and rows with no price
3. Asks the user for an item
4. Prints the average price at each market and names the cheapest one
5. Saves a chart
6. Shows a clear message if the item is not in the data

If you do not know how to begin, open [starter/market_prices.py](starter/market_prices.py) and fill in the missing parts.

### Test your program

Enter `tomatoes`. You should see:

```
Ashaiman: GHS 32.50
Kaneshie: GHS 37.00
Makola: GHS 40.00
Cheapest: Ashaiman
```

Then enter `yam`. The program should show a message and not an error.

### Publish it

1. Sign in at https://github.com and create a new public repository named `market-prices`.
2. Choose **Add file**, then **Upload files**. Drag in your program, your chart, and the whole `data` folder.
3. Add a `README.md` file. You can use this text:

   ```
   # Market prices

   This program compares the price of an item across three markets.
   The prices are made up for practice.

   To run it:
   python -m pip install pandas matplotlib
   python market_prices.py
   ```

4. Open your repository link in a private window to check that other people can see it.
5. Show the page to a mentor and explain one part of your code.

Never upload passwords, phone numbers, or other private information to a public repository.

**You are finished when** a mentor can open your link and see your program, your chart, and your README.

Take the [quiz](quiz.md) again before you leave.

## Keep learning

- The official Python tutorial: https://docs.python.org/3/tutorial/
- The pandas beginner guide: https://pandas.pydata.org/docs/getting_started/
- Python in Ghana: PyCon Ghana, at https://gh.pycon.org
