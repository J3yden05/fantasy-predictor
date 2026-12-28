import pandas as pd 
from sklearn.linear_model import LinearRegression

FEATURES = ["SEASON_AVG", "LAST_5", "MIN_5", "DAYS_REST", "HOME",]

games = pd.read_csv("features.csv")
train = games[games["GAME_DATE"] < "2026-12-10"]
test = games[games["GAME_DATE"] >= "2026-12-10"].copy()

model = LinearRegression()
model.fit(train[FEATURES], train["FANTASY"]) 

test["MODEL"] = model.predict(test[FEATURES])

model_error = (test["MODEL"] - test["FANTASY"]).abs().mean()
season_error = (test["SEASON_AVG"] - test["FANTASY"]).abs().mean()

print("Trained on:", len(train), "games")
print("Tested on:", len(test), "games")
print("Season average error:", round(season_error, 2))
print("Model error:", round(model_error, 2))

for name, weight in zip(FEATURES, model.coef_) :
    print(name, round(weight, 2))

