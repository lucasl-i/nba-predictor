import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import log_loss

CUTOFF = "2025-10-01"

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
y_train_win = train["team_winner"]
y_train_margin = train["margin"]

X_test = test[feature_cols] 
y_test_win = test["team_winner"]
y_test_margin = test["margin"]

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train) #learn average/spread from TRAIN only, then rescale it
X_test = scaler.transform(X_test)       #reuse the TRAIN ruler; never remeasure on test (causes leak)

#Train on past games, predict future games
win_model = LogisticRegression()
win_model.fit(X_train, y_train_win)       #learn one weight per feature from past games and their results
win_predictions = win_model.predict(X_test)                     #predicting result only with features of test games
print("Accuracy:", accuracy_score(y_test_win, win_predictions)) #compares prediction with actual test winners

#measure how far off predictions are from real margins
margin_model = Ridge()
margin_model.fit(X_train, y_train_margin) #learn one weight per feature from past games and their results
margin_predictions = margin_model.predict(X_test)                     #predicting result only with features of test games

avg_margin = y_train_margin.mean()
baseline_predictions = [avg_margin] * len(y_test_margin)

probabilities = win_model.predict_proba(X_test)[:, 1]   #home team win probability for each game
print("Model log loss:", log_loss(y_test_win, probabilities)) #win prob scoring (if predict 90% and loses, punishes harder than if lose at 50% prediction)

baseline_prob = y_train_win.mean()                       # about 0.55
baseline_probs = [baseline_prob] * len(y_test_win)       # 0.55 repeated 1,231 times
print("Baseline log loss:", log_loss(y_test_win, baseline_probs))

print("Baseline MAE:", mean_absolute_error(y_test_margin, baseline_predictions)) #misses true margin by 12.6
print("Ridge MAE:", mean_absolute_error(y_test_margin, margin_predictions))             #misses true margin by 11.0

print("Ridge as winner predictor:", accuracy_score(y_test_win, margin_predictions > 0)) #model has Ridge as winner 66.9% over logistic regression