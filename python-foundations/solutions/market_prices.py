"""Day 2 project: compare the price of an item across markets.

Run this from the python-foundations folder:
    python solutions/market_prices.py
"""

import matplotlib.pyplot as plt
import pandas as pd


def load_prices(path):
    prices = pd.read_csv(path)
    return prices.drop_duplicates().dropna(subset=["price_ghs"])


def average_by_market(prices, item):
    rows = prices[prices["item"] == item]
    return rows.groupby("market")["price_ghs"].mean().sort_values()


def main():
    prices = load_prices("data/market_prices.csv")
    item = input("Item (tomatoes, rice, onions, gari): ").strip().lower()
    averages = average_by_market(prices, item)

    if averages.empty:
        print(f"There are no prices for '{item}' in the data.")
        return

    for market, price in averages.items():
        print(f"{market}: GHS {price:.2f}")
    print(f"Cheapest: {averages.index[0]}")

    plt.bar(averages.index, averages.values)
    plt.title(f"Average price of {item} by market")
    plt.ylabel("Price per bowl (GHS)")
    plt.savefig(f"{item}.png")
    print(f"Chart saved as {item}.png")


if __name__ == "__main__":
    main()
