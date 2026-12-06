import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

CUTOFF = "2024-10-01"

data = pd.read_csv("data/model_data.csv")                      

train = data[data["game_date"] < CUTOFF]    #3534 (4765-1231)
test = data[data["game_date"] >= CUTOFF]    #1231 (same as the '24-25 games Elo was scored on)                        
print(len(train), len(test))                  

#features (X) and who won (y)
feature_cols = ["home_avg_pts", "home_allowed_pts", "home_win_pct",
                "away_avg_pts", "away_allowed_pts", "away_win_pct",
                "elo_diff"]
X_train = train[feature_cols]
y_train = train["team_winner"]
X_test = test[feature_cols] 
y_test = test["team_winner"]

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train) #learn average/spread from TRAIN only, then rescale it
X_test = scaler.transform(X_test)       #reuse the TRAIN ruler; never remeasure on test (causes leak)

#training on past games and predict future games
model = LogisticRegression()
model.fit(X_train, y_train)                             #learn one weight per feature from past games and their results
predictions = model.predict(X_test)                     #predicting result only with features of test games
print("Accuracy:", accuracy_score(y_test, predictions)) #compares prediction with actual test winners