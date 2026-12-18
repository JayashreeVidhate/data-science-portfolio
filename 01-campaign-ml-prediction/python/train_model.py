"""
Train and compare ML models for campaign performance prediction.
"""
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

def load_data(path="../data/campaigns.csv"):
    return pd.read_csv(path)

def build_pipeline(model):
    cat_cols = ["channel", "creative_type", "audience_segment"]
    num_cols = ["budget_eur", "duration_days", "day_of_week"]
    pre = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ("num", "passthrough", num_cols),
    ])
    return Pipeline([("pre", pre), ("model", model)])

def main():
    df = load_data()
    X = df.drop(columns=["revenue_eur"])
    y = df["revenue_eur"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    results = {}
    for name, model in {
        "RandomForest": RandomForestRegressor(random_state=42),
        "Ridge": Ridge(),
    }.items():
        pipe = build_pipeline(model)
        param_grid = {}
        if name == "RandomForest":
            param_grid = {"model__n_estimators": [50, 100], "model__max_depth": [5, 10]}
        if name == "Ridge":
            param_grid = {"model__alpha": [0.1, 1.0, 10.0]}

        gs = GridSearchCV(pipe, param_grid, cv=5, scoring="r2")
        gs.fit(X_train, y_train)
        preds = gs.predict(X_test)
        results[name] = {
            "best_params": gs.best_params_,
            "r2": round(r2_score(y_test, preds), 3),
            "rmse": round(np.sqrt(mean_squared_error(y_test, preds)), 2),
        }

    for k, v in results.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
