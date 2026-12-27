from nba_api.stats.endpoints import leaguegamelog

log = leaguegamelog.LeagueGameLog(
    season="2026-27",
    player_or_team_abbreviation="P", 
)
games = log.get_data_frames()[0]

games.to_csv("all_games.csv", index=False)

print("Rows:", len(games))
print("Players:", games["PLAYER_ID"].nunique())
print(games[["GAME_DATE", "PLAYER_NAME", "PTS", "REB", "AST"]].tail())