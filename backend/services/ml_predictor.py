import joblib
import pandas as pd

model = joblib.load("ml/candidate_model.pkl")

def predict_candidate(dimensions):

    features = pd.DataFrame([{
        "technical_depth": dimensions["technical_depth"],
        "problem_solving": dimensions["problem_solving"],
        "project_maturity": dimensions["project_maturity"],
        "learning_activity": dimensions["learning_activity"],
        "engineering_presence": dimensions["engineering_presence"]
    }])

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    return {
        "selected": int(prediction),
        "probability": round(probability * 100, 2)
    }