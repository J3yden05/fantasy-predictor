import pandas as pd 

SCORING = {
    "FGM": 2,
    "FGA": -0.45,
    "FTM": 1,
    "FTA": -0.75,
    "FG3M": 3,
    "PTS": 0.5, 
    "REB": 1.5,
    "AST": 2,
    "STL": 3,
    "BLK": 3,
    "TOV": -2
}

games = pd.read_csv("all_games.csv")
games["FANTASY"] = 0.0

for stat, points in SCORING.items():
    games["FANTASY"] = games["FANTASY"] + games[stat] * points 
big_stats = ["PTS", "REB", "AST", "STL", "BLK"]
tens = (games[big_stats] >=10).sum(axis=1)

games.loc[tens >=2, "FANTASY"] += 3
games.loc[tens >=3, "FANTASY"] += 5

averages = games.groupby("PLAYER_NAME")["FANTASY"].mean()

print(averages.sort_values(ascending=False).head(10).round(1))
print("Barnes:", round(averages["Scottie Barnes"], 1))

games.to_csv("all_scored.csv", index=False)