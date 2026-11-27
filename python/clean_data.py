import pandas as pd

data = pd.read_csv("../data/2024_players_details.csv")
data.columns = data.columns.str.strip()

data = data.drop_duplicates()
if "ID" in data.columns:
    data = data.drop_duplicates(subset=["ID"], keep="first")

text_cols = [
    "battingStyles",
    "longBattingStyles",
    "bowlingStyles",
    "longBowlingStyles",
    "playingRoles",
]
for col in text_cols:
    if col in data.columns:
        data[col] = data[col].fillna("Not Specified")

name_col = (
    "Name" if "Name" in data.columns else ("name" if "name" in data.columns else None)
)
preview_cols = [
    c
    for c in ["ID", name_col, "longName", "playingRoles", "battingStyles"]
    if c and c in data.columns
]

print("Clean Dataset Preview:")
print(data[preview_cols].head())
print("\nTotal Records After Cleaning:", len(data))

data.to_csv("../data/cleaned_2024_players_details.csv", index=False)
print("Saved cleaned dataset to ../data/cleaned_2024_players_details.csv")