"""Answers to the day 2 exercises.

Run this from the python-foundations folder:
    python solutions/day2_exercises.py
"""

import csv

import matplotlib.pyplot as plt
import pandas as pd

PATH = "data/market_prices.csv"


# Session 1


def read_rows(path):
    try:
        with open(path, newline="") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        print(f"I cannot find {path}. Check the name and the folder.")
        return []


def to_number(text):
    try:
        return float(text)
    except ValueError:
        return None


def session_1():
    rows = read_rows(PATH)

    for row in rows:
        if row["market"] == "Makola":
            print(row)

    counts = {}
    for row in rows:
        counts[row["market"]] = counts.get(row["market"], 0) + 1
    print("Rows for each market:", counts)

    highest = None
    for row in rows:
        price = to_number(row["price_ghs"])
        if price is None:
            continue
        if highest is None or price > float(highest["price_ghs"]):
            highest = row
    print(
        f"Highest: {highest['item']} at {highest['market']}, "
        f"week {highest['week']}, GHS {highest['price_ghs']}"
    )

    read_rows("data/wrong_name.csv")


# Extra: save expenses to a CSV file


def save_expenses(expenses, path):
    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)


# Session 2


def session_2():
    prices = pd.read_csv(PATH)
    clean = prices.drop_duplicates().dropna(subset=["price_ghs"])

    # 1. Three rows: one repeated row and two rows with no price.
    print("Rows removed:", len(prices) - len(clean))

    tomatoes = clean[clean["item"] == "tomatoes"]
    print(tomatoes.groupby("market")["price_ghs"].mean())

    gari = clean[clean["item"] == "gari"]
    print("Cheapest gari:", gari.groupby("market")["price_ghs"].mean().idxmin())

    print(clean.sort_values("price_ghs", ascending=False).head())
    clean.to_csv("clean_prices.csv", index=False)

    # Extra: the average goes up from week 1 to week 2, but the comparison is
    # not fair. Ashaiman is the cheapest market in week 1 and has no price in
    # week 2, so the week 2 average leaves it out.
    rice = clean[clean["item"] == "rice"]
    print(rice.groupby("week")["price_ghs"].mean())
    print(rice.pivot_table(index="market", columns="week", values="price_ghs"))

    return clean


# Session 3


def session_3(clean):
    averages = clean.groupby("item")["price_ghs"].mean().sort_values()
    plt.figure()
    plt.barh(averages.index, averages.values)
    plt.title("Average price of each item")
    plt.xlabel("Price per bowl (GHS)")
    plt.tight_layout()
    plt.savefig("items.png")

    gari = clean[clean["item"] == "gari"]
    table = gari.pivot_table(index="market", columns="week", values="price_ghs")
    table.plot.bar(rot=0, title="Price of gari by week")
    plt.ylabel("Price per bowl (GHS)")
    plt.tight_layout()
    plt.savefig("gari_by_week.png")
    print("Charts saved as items.png and gari_by_week.png")


if __name__ == "__main__":
    session_1()
    session_3(session_2())
