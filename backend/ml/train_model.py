import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("ml/candidate_data.csv")

X = data[
    [
        "technical_depth",
        "problem_solving",
        "project_maturity",
        "learning_activity",
        "engineering_presence"
    ]
]

y = data["selected"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "ml/candidate_model.pkl")

print("ML model trained successfully with candidate dimensions")