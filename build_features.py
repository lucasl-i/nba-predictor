import pandas as pd

games = pd.read_csv("data/games.csv")

home_view = pd.DataFrame({
    "game_date": games["game_date"],
    "team": games["team_name"],
    "points_scored": games["team_score"],
    "points_allowed": games["opponent_team_score"],
    "won": games["team_winner"],
    "is_home": 1,
})

away_view = pd.DataFrame({
    "game_date": games["game_date"],
    "team": games["opponent_team_name"],
    "points_scored": games["opponent_team_score"],
    "points_allowed": games["team_score"],
    "won": ~games["team_winner"],     # ~ flips True/False
    "is_home": 0,
})

team_games = pd.concat([home_view, away_view])
team_games = team_games.sort_values(by="game_date")

# print(len(team_games))                    # should be 9844
# print(team_games["team"].value_counts())  # every team 328 or 329
# team_games.to_csv("data/team_games.csv", index=False)

# calculate team average points in last 10 games
team_games["avg_pts_last10"] = team_games.groupby("team")["points_scored"].transform(
    lambda x : x.shift(1).rolling(10).mean()
)

# calculate team win% with last 10 games
team_games["win_pct_last10"] = team_games.groupby("team")["won"].transform(
    lambda x : x.shift(1).rolling(10).mean()
)

celtics = team_games[team_games["team"] == "Celtics"]
print(celtics[["game_date", "points_scored", "won", "avg_pts_last10", "win_pct_last10"]].head(12))