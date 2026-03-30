from __future__ import annotations

import os
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

try:
    import mlflow
except Exception:  # pragma: no cover
    mlflow = None

from evaluate import classification_metrics, pretty_classification_report
from feature_engineering import build_features

DATA_PATH = "data/raw/supply_chain_data.csv"
MODEL_PATH = "models/lead_time_risk_model.pkl"


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df = build_features(df)

    features = [
        "supplier_id", "product_id", "region", "month",
        "historical_demand", "order_quantity", "inventory_on_hand",
        "reorder_point", "promised_lead_time_days", "unit_cost",
        "defect_rate", "stockout_flag", "inventory_gap", "demand_to_stock_ratio",
    ]
    X = df[features]
    y = df["lead_time_risk"]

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
            ("classifier", RandomForestClassifier(n_estimators=250, random_state=42, class_weight="balanced")),
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    if mlflow:
        mlflow.set_experiment("supply_chain_risk_classification")
        with mlflow.start_run(run_name="random_forest_lead_time_risk"):
            model.fit(X_train, y_train)
            preds = model.predict(X_test)
            metrics = classification_metrics(y_test, preds)
            mlflow.log_params({"model": "RandomForestClassifier", "n_estimators": 250})
            mlflow.log_metrics(metrics)
            report_path = "reports/classification_report.txt"
            os.makedirs("reports", exist_ok=True)
            with open(report_path, "w", encoding="utf-8") as f:
                f.write(pretty_classification_report(y_test, preds))
            mlflow.log_artifact(report_path)
    else:
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        metrics = classification_metrics(y_test, preds)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print("Classification metrics:", metrics)
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
