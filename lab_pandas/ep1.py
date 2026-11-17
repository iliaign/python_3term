import pandas as pd

transactions = pd.read_csv("transactions.csv")
successful = transactions[transactions["STATUS"] == "OK"]

print("3 largest payments:")
print(successful.nlargest(3, "SUM")[["CONTRACTOR", "SUM"]].to_string(index=False))

umbrella_payments = successful[successful["CONTRACTOR"] == "Umbrella, Inc"]
print("\nUmbrella, Inc total:", umbrella_payments["SUM"].sum())