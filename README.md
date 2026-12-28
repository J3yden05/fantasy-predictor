# Fantasy Basketball Predictor

A web app that predicts how many fantasy points an NBA player will score in his next game, using my Yahoo league's scoring rules.

## How it works

1. Downloads every player's box scores for the 2026-27 season (10,241 rows, 505 players)
2. Converts them to fantasy points. I checked 10 games against Yahoo and they all matched.
3. Builds five clues for each game, using only information from before tip-off:
   - Season average
   - Average over the last 5 games
   - Average minutes over the last 5 games
   - Days since his last game
   - Home or away
4. Trains a linear regression model on those clues

## Results

Trained on 3,193 games before Dec 10 and tested on 1,508 games after. Only includes players averaging 20 or more fantasy points.

| Method | Average error (points) |
|---|---|
| Guess his season average | 11.15 |
| My model | 11.02 |

## What I learned

- **Small samples can fool you.** For Scottie Barnes, his last 5 games predicted better than his season average. Across 4,701 games for the whole league, the season average won.
- **A good idea doesn't always help.** I measured how much offense was missing when teammates were out. The error went from 11.02 to 11.03, so I left it out.
- **Only use what you'd know before the game.** Including the current game in an average would make the results look better than they are.

## Limitations

- It is only slightly better than guessing the season average.
- It doesn't know about injuries, matchups, or lineup changes.
- Choosing home or away barely changes the prediction (about 0.2 points), because the model found it doesn't matter much.
- The "days since his last game" slider stops at 14, so it can't handle players who have been out longer.
- Stats are saved through Dec 26, 2026, and don't update on their own.

## Run it

```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```