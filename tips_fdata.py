import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv("datasets/tips.csv")

print("Tips Dataset:")
print(df.head())

# 1. Extract total_bill and tip as NumPy arrays
total_bill = df["total_bill"].to_numpy()
tip = df["tip"].to_numpy()

print("\nTotal Bill Array:")
print(total_bill)

print("\nTip Array:")
print(tip)

# 2. Detect missing values
print("\nMissing values in total_bill:")
print(df["total_bill"].isnull().sum())

print("\nMissing values in tip:")
print(df["tip"].isnull().sum())

# 3. Fill missing tip with median
median_tip = df["tip"].median()

df["tip"] = df["tip"].fillna(median_tip)

print("\nMissing values after filling:")
print(df["tip"].isnull().sum())

# 4. Rank customers by tip percentage
df["tip_percentage"] = (df["tip"] / df["total_bill"]) * 100

df["rank"] = df["tip_percentage"].rank(
    ascending=False,
    method="dense"
)

print("\nCustomers ranked by tip percentage:")
print(
    df.sort_values("rank")[
        ["total_bill", "tip", "tip_percentage", "rank"]
    ]
)

# 5. Scatter plot: Total Bill vs Tip
plt.figure(figsize=(8, 5))

plt.scatter(
    df["total_bill"],
    df["tip"],
    color="red"
)

plt.title("Total Bill vs Tip")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.grid()

plt.show()