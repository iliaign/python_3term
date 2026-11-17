import pandas as pd
import matplotlib.pyplot as plt

raw_flights = pd.read_csv("flights.csv")
cargo_stats = raw_flights.groupby("CARGO").agg(
    FLIGHTS=("CARGO", "size"),
    PRICE=("PRICE", "sum"),
    WEIGHT=("WEIGHT", "sum"),
)
print(cargo_stats)

chart_titles = ["Number of flights", "Total cargo price", "Total cargo weight"]
fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(12, 4))
for i, metric in enumerate(["FLIGHTS", "PRICE", "WEIGHT"]):
    axes[i].bar(cargo_stats.index, cargo_stats[metric])
    axes[i].set_title(chart_titles[i])
    axes[i].grid(True, axis="y")
    axes[i].set_axisbelow(True)
plt.show()