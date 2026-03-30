from __future__ import annotations

import os
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

try:
    import mlflow
except Exception:  # pragma: no cover
    mlflow = None

from evaluate import regression_metrics
from feature_engineering import build_features

DATA_PATH = "data/raw/supply_chain_data.csv"
MODEL_PATH = "models/demand_forecast_model.pkl"


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df = build_features(df)

    features = [
        "supplier_id", "product_id", "region", "month", "order_quantity",
        "inventory_on_hand", "reorder_point", "promised_lead_time_days",
        "unit_cost", "defect_rate", "late_delivery_flag", "inventory_gap",
        "cost_risk_score",
    ]
    X = df[features]
    y = df["historical_demand"]

    cat_cols = ["supplier_id", "product_id", "region"]
    num_cols = [c for c in features if c not in cat_cols]

    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
            ("num", StandardScaler(), num_cols),
        ]
    )

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("regressor", RandomForestRegressor(n_estimators=300, random_state=42)),
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    if mlflow:
        mlflow.set_experiment("demand_forecasting")
        with mlflow.start_run(run_name="random_forest_forecast"):
            model.fit(X_train, y_train)
            preds = model.predict(X_test)
            metrics = regression_metrics(y_test, preds)
            mlflow.log_params({"model": "RandomForestRegressor", "n_estimators": 300})
            mlflow.log_metrics(metrics)
    else:
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        metrics = regression_metrics(y_test, preds)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print("Forecasting metrics:", metrics)
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
