import pandas as pd

games = pd.read_csv("data/games_elo.csv")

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

# calculate team average points in last 10 games
team_games["avg_pts_last10"] = team_games.groupby("team")["points_scored"].transform(
    lambda x : x.shift(1).rolling(10).mean()
)

team_games["avg_allowed_last10"] = team_games.groupby("team")["points_allowed"].transform(
    lambda x : x.shift(1).rolling(10).mean()
)

# calculate team win% with last 10 games
team_games["win_pct_last10"] = team_games.groupby("team")["won"].transform(
    lambda x : x.shift(1).rolling(10).mean()
)

features = team_games[["game_date", "team", "avg_pts_last10", "avg_allowed_last10", "win_pct_last10"]]

home = games.merge(
    features,
    left_on=["game_date", "team_name"],
    right_on=["game_date", "team"],
)
home = home.drop(columns=["team"])

home = home.rename(columns={
    "avg_pts_last10": "home_avg_pts",
    "avg_allowed_last10": "home_allowed_pts",
    "win_pct_last10": "home_win_pct"
})

# merge home features and away features
model_data = home.merge(
    features,
    left_on=["game_date", "opponent_team_name"],
    right_on=["game_date", "team"],
)

model_data = model_data.rename(columns={
    "avg_pts_last10": "away_avg_pts",
    "avg_allowed_last10": "away_allowed_pts",
    "win_pct_last10": "away_win_pct"
})

model_data = model_data.drop(columns=["team"])

print("After merges:", len(model_data)) #4922
model_data = model_data.dropna()
print("After dropna:", len(model_data)) #4965

model_data.to_csv("data/model_data.csv", index=False)