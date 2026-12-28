import pandas as pd

games = pd.read_csv("all_scored.csv")
games ["GAME_DATE"] = pd.to_datetime(games["GAME_DATE"])
player = games.groupby("PLAYER_ID")

games["SEASON_AVG"] = player["FANTASY"].transform(lambda x: x.expanding().mean().shift(1))
games["LAST_5"] = player["FANTASY"].transform(lambda x : x.rolling(5).mean().shift(1))
games["MIN_5"]= player["MIN"].transform(lambda x : x.rolling(5).mean().shift(1))
games["DAYS_REST"] = player["GAME_DATE"].diff().dt.days
games["HOME"] = games["MATCHUP"].str.contains("vs.", regex=False).astype(int)

missing = pd.read_csv("missing.csv")
missing["GAME_DATE"] = pd.to_datetime(missing["GAME_DATE"])
games = games.merge(missing, on=["GAME_DATE", "TEAM_ABBREVIATION"])

FEATURES = ["SEASON_AVG", "LAST_5", "MIN_5", "DAYS_REST", "HOME", "MISSING"]

games = games.dropna(subset=FEATURES)
games= games[games["SEASON_AVG"] >= 20]
games.to_csv("features.csv", index=False)

print("Games:", len(games))
print(games[["PLAYER_NAME", "TEAM_ABBREVIATION", "FANTASY"] + FEATURES].tail().round(1))