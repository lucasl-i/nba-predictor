import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error

CUTOFF = "2024-10-01"

data = pd.read_csv("data/model_data.csv")                      
data["margin"] = data["team_score"] - data["opponent_team_score"]

train = data[data["game_date"] < CUTOFF]    #3534 (4765-1231)
test = data[data["game_date"] >= CUTOFF]    #1231 (same as the '24-25 games Elo was scored on)                        
print(len(train), len(test))                  

#features (X) and margin (y)
feature_cols = ["home_avg_pts", "home_allowed_pts", "home_win_pct",
                "away_avg_pts", "away_allowed_pts", "away_win_pct",
                "elo_diff"]
X_train = train[feature_cols]
y_train = train["margin"]
X_test = test[feature_cols] 
y_test = test["margin"]

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train) #learn average/spread from TRAIN only, then rescale it
X_test = scaler.transform(X_test)       #reuse the TRAIN ruler; never remeasure on test (causes leak)

#measure how far off predictions are from real margins
model = Ridge()
model.fit(X_train, y_train)                             #learn one weight per feature from past games and their results
predictions = model.predict(X_test)                     #predicting result only with features of test games

avg_margin = y_train.mean()
baseline_predictions = [avg_margin] * len(y_test)

print("Baseline MAE:", mean_absolute_error(y_test, baseline_predictions)) #misses true margin by 12.6
print("Ridge MAE:", mean_absolute_error(y_test, predictions))             #misses true margin by 11.0