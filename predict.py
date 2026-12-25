import os
import joblib
import numpy as np
from model.preprocess import prepare_input

MODEL_PATH = os.path.join(os.path.dirname(__file__), "salary_model.pkl")
model = joblib.load(MODEL_PATH)

def inference(data: dict) -> dict:
    df = prepare_input(
        age=data["age"],
        gender=data["gender"],
        education=data["education"],
        job_title=data["job_title"],
        experience=data["experience"]
    )

    predicted_salary = float(model.predict(df)[0])

    transformed_X = model.named_steps["preprocessor"].transform(df)
    rf_estimator = model.named_steps["regressor"]
    tree_preds = np.array([tree.predict(transformed_X)[0] for tree in rf_estimator.estimators_])

    low_est = float(np.percentile(tree_preds, 15))
    high_est = float(np.percentile(tree_preds, 85))

    return {
        "predicted_salary": round(predicted_salary, 2),
        "range_low": round(low_est, 2),
        "range_high": round(high_est, 2)
    }
