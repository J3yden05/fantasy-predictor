from nba_api.stats.static import players
from nba_api.stats.endpoints import playergamelog

player = players.find_players_by_full_name("Scottie Barnes")[0]
log = playergamelog.PlayerGameLog(player_id=player["id"], season="2026-27")
games = log.get_data_frames()[0]

print(games[["GAME_DATE", "MATCHUP", "MIN", "PTS", "REB", "AST"]].head())

games.to_csv("barnes.csv", index=False)
print("Games saved:", len(games))