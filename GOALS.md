# NBA Game Predictor: Goals and Progress

Goal: predict who wins an NBA game (win probability) and by how many points (margin), using only information available before tip-off.

All results below are measured on the 2024-25 regular season (1,231 games), which the models never saw during training.

## Progress

- [x] 1. Setup: Python, venv, GitHub repo
- [x] 2. Download data (`get_data.py`): 4 seasons of ESPN box scores
- [x] 3. Clean games table (`build_games.py`): 4,922 games, 30 teams, sorted by date
- [x] 4. Baseline: always pick the home team
- [x] 5. Elo ratings with home-court bonus (`elo.py`)
- [x] 6. Rolling features (`build_features.py`): 6 features, shifted to avoid leakage
- [x] 7. Logistic regression (`train_model.py`) with a time-based split
- [x] 8. Add Elo as a feature (`elo_diff`, using pre-game ratings only)
- [x] 9. Margin model: Ridge regression for point margin (report MAE)
- [x] 10. Compare and tune: feature sets, training on 1 vs 3 seasons, log loss
- [ ] 11. Streamlit app: pick two teams, see win probability and expected margin
- [ ] 12. README and resume: fill in measured numbers, explain the method

## Results (2024-25 season, 1,231 games)

| Model | Accuracy | Notes |
|---|---|---|
| Always pick home team | 54.3% | Baseline |
| Elo with home bonus (+50) | 66.0% | K = 20, ratings built on all earlier games |
| Logistic regression, 6 rolling features | 64.6% | Scaled, trained on 2021-22 to 2023-24 |
| Logistic regression + Elo difference | 66.8% | Added elo_diff to 6 rolling features |
| Ridge regression (margin, MAE) | misses true margin by 11.0 | Baseline (average margin) misses true margin by 12.6; same 7 features |
| Using only elo_diff as feature | 66.1% | -0.7% compared to using the 7 features |
| Using only 1 season rather than 3 | 67.3% | +0.5% compared to using 3 seasons, about the same result |

Rule of thumb: on 1,231 games, differences under about 1.5 points can be random noise. Do not over-read small gaps.

## Rules I follow (to keep results honest)

- Features for a game only use games played before it (`shift(1)` inside each team's group).
- Always split by time, never randomly: train on the past, test on the future.
- Fit the scaler on training data only.
- Touch the final test season once, at the end. Tune on earlier seasons.
- Never write a number on the resume that I have not measured.

## Feature ideas (check the final count before writing it on the resume)

Built so far (6): rolling 10-game points scored, points allowed and win % for each team (home and away).

To consider adding: Elo difference, rest days, back-to-back flag, rolling FG%, 3P%, turnovers, rebounds, assists.

## Open questions to answer in the README

- Should the rolling window reset at the start of each season, or carry over?
- Does training on one season perform as well as training on three?
- Which K and home-bonus values are reasonable, and how sensitive is accuracy to them?
- Why is the Cup final in the data (4,922 games instead of 4,920)? Decision: keep it.
- Why does using 1 (elo_diff) vs 7 features only equate to a 0.7% accuracy difference?

## Resume bullets (targets, do not send until each part is built and measured)

English:

* Developed a win probability and point margin model in Python (pandas, NumPy, scikit-learn), engineering [N] rolling and contextual features from [4,900+] historical NBA regular-season games
* Built an end-to-end machine learning pipeline for data collection, feature engineering, model training, and evaluation using Elo ratings, logistic regression (win probability), and Ridge regression (point margin), validated on a time-based train/test split; achieved [X%] prediction accuracy vs. a [54.3%] home-team baseline

Français:

* Développé un modèle de probabilité de victoire et d'écart de points en Python (pandas, NumPy, scikit-learn), avec [N] variables glissantes et contextuelles construites à partir de [4 900+] matchs historiques de saison régulière de la NBA
* Conçu un pipeline d'apprentissage automatique de bout en bout pour la collecte de données, la création de variables, l'entraînement et l'évaluation avec des cotes Elo, une régression logistique (probabilité de victoire) et une régression Ridge (écart de points), validé sur une séparation temporelle entraînement/test; obtenu une précision de [X %] contre [54,3 %] pour la référence « l'équipe locale gagne »

## How to reproduce

```
python get_data.py
python build_games.py
python elo.py
python build_features.py
python train_model.py
```