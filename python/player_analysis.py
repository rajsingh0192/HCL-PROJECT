import pandas as pd

data = pd.read_csv("../data/cleaned_2024_players_details.csv")
data.columns = data.columns.str.strip()

print("IPL 2024 Players Dataset")
print(data.head())

print("\nTotal Players:", len(data))

if "playingRoles" in data.columns:
  print("\nPlayers by Playing Role:")
  print(data["playingRoles"].value_counts())

if "battingStyles" in data.columns:
  print("\nTop 10 Batting Styles:")
  print(data["battingStyles"].value_counts().head(10))

if "bowlingStyles" in data.columns:
  print("\nTop 10 Bowling Styles:")
  print(data["bowlingStyles"].value_counts().head(10))