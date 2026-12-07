import pandas as pd

games = pd.read_csv("data/games.csv")                    # load the file into a table
print(games["game_date"].max())                          # the latest game date
print(len(games[games["game_date"] >= "2025-10-01"]))    # games in the 2025-26 season