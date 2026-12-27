import pandas as pd 

games = pd.read_csv("barnes_scored.csv")
games = games.iloc[::-1].reset_index(drop=True)

games["PREDICTED"] = games["FANTASY"].expanding().mean().shift(1)
games["ERROR"] = (games["PREDICTED"] - games["FANTASY"]).abs()

games["LAST_5"] = games["FANTASY"].rolling(5).mean().shift(1)
games["ERROR_5"] = (games["LAST_5"] - games["FANTASY"]).abs()

print(games[["GAME_DATE", "FANTASY", "PREDICTED", "LAST_5"]].round(1))

fair = games.dropna()
print("Season average error:", round(fair["ERROR"].mean(), 1))
print("Last 5 error:", round(fair["ERROR_5"].mean(), 1))