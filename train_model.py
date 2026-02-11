import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

data = {
    "age_months": [2, 4, 6, 9, 12, 3, 8, 15],
    "past_missed": [0, 0, 1, 2, 3, 0, 2, 3],
    "reminders_ignored": [0, 1, 2, 2, 3, 0, 3, 3],
    "distance_km": [1, 2, 4, 6, 10, 1, 8, 12],
    "risk": [0, 0, 1, 1, 1, 0, 1, 1]
}

df = pd.DataFrame(data)

X = df[["age_months", "past_missed", "reminders_ignored", "distance_km"]]
y = df["risk"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model trained and saved")
