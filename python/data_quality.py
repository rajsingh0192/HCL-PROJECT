import pandas as pd

data = pd.read_csv("../data/2024_players_details.csv")

print("Total Rows:", len(data))
print("\nColumns:", list(data.columns))

print("\nMissing Values:")
print(data.isnull().sum())

print("\nDuplicate Rows:", data.duplicated().sum())
print("Duplicate IDs:", data["ID"].duplicated().sum())