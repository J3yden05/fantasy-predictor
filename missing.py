import pandas as pd 

games = pd.read_csv("all_scored.csv")
games["USED"] = games["FGA"] + 0.44 * games["FTA"] + games["TOV"]

results = []

for team, rows in games.groupby("TEAM_ABBREVIATION"):
    table = rows.pivot(index="GAME_DATE", columns="PLAYER_ID", values="USED")

    average = table.expanding().mean().shift(1)
    recent = table.notna().astype(int).rolling(10, min_periods=1).sum().shift(1) > 0
    out = table.isna() & recent 

    missing = average.where(out).sum(axis=1).reset_index(name="MISSING")
    missing["TEAM_ABBREVIATION"] = team
    results.append(missing)

missing = pd.concat(results)
missing.to_csv("missing.csv", index=False)

toronto = missing[missing["TEAM_ABBREVIATION"] == "TOR"]
print(toronto.tail(10).round(1))