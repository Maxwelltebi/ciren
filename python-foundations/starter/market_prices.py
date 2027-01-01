"""Day 2 project: fill in each part marked TODO.

Copy this file to the python-foundations folder, then run:
    python market_prices.py
"""

import pandas as pd


def load_prices(path):
    prices = pd.read_csv(path)
    # TODO: remove repeated rows and rows with no price
    return prices


def main():
    prices = load_prices("data/market_prices.csv")
    print("Rows after cleaning:", len(prices))  # should be 22

    item = input("Item (tomatoes, rice, onions, gari): ").strip().lower()
    print("You chose", item)
    # TODO: keep only the rows for this item
    # TODO: show a message and stop if there are no rows
    # TODO: print the average price at each market, and the cheapest market
    # TODO: make a bar chart with a title and a label, and save it


if __name__ == "__main__":
    main()
