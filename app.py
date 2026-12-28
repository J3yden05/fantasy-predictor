import pandas as pd 
import streamlit as st
from sklearn.linear_model import LinearRegression

FEATURES = ["SEASON_AVG", "LAST_5", "MIN_5", "DAYS_REST", "HOME"]

past = pd.read_csv("features.csv")
model = LinearRegression()
model.fit(past[FEATURES], past["FANTASY"])

games = pd.read_csv("all_scored.csv")

st.title("Fantasy Basketball Predictor")

name = st.selectbox("Player", sorted(past["PLAYER_NAME"].unique()))
place = st.radio("Where is the game?", ["Home", "Away"])
rest = st.slider("Days since his last game", 1, 30, 2)

player = games[games["PLAYER_NAME"] == name]

clues = pd.DataFrame([{
    "SEASON_AVG": player["FANTASY"].mean(),
    "LAST_5": player["FANTASY"].tail(5).mean(),
    "MIN_5": player["MIN"].tail(5).mean(),
    "DAYS_REST": rest, 
    "HOME": 1 if place == "Home" else 0, 
}])

guess = model.predict(clues[FEATURES])[0]

st.metric("Predicted fantasy points", round(guess, 1))
st.line_chart(player, x="GAME_DATE", y="FANTASY")

st.caption("On average, preduictions are off by about 11 points. States through Dec 26, ,2026")