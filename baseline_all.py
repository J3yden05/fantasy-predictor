import pandas as pd 

games = pd.read_csv("all_scored.csv")
player = games.groupby("PLAYER_ID")["FANTASY"]

games["SEASON_AVG"] = player.transform(lambda x: x.expanding().mean().shift(1))
games["LAST_5"] = player.transform(lambda x: x.rolling(5).mean().shift(1))

games["ERROR_SEASON"] = (games["SEASON_AVG"] - games["FANTASY"]).abs()
games["ERROR_5"] = (games["LAST_5"] - games["FANTASY"]).abs()

fair = games.dropna(subset=["SEASON_AVG", "LAST_5"])
fair = fair[fair["SEASON_AVG"] >= 20]

print("Games graded:", len(fair))
print("Season average error:", round(fair["ERROR_SEASON"].mean(), 1))
print("Last 5 error:", round(fair["ERROR_5"].mean(), 1))