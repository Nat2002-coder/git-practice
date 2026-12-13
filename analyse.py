import pandas as pd

data = pd.read_csv("dependencies.csv")

print("=== DEPENDENCY RISK ANALYSIS ===")

print("\nAll packages:")
print(data)

risky = data[data["score"] < 60]

print("\nPackages with low security scores:")
print(risky)

total = data["vulnerabilities"].sum()

print("\nTotal reported vulnerabilities:", total)

average = data.groupby("ecosystem")["score"].mean()

print("\nAverage security score by ecosystem:")
print(average)