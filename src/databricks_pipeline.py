"""Databricks-style pipeline sketch.

This file intentionally demonstrates how the project would be structured
for a Databricks / Unity Catalog / MLflow workflow.
It runs locally, but the comments show how it maps to enterprise usage.
"""

from __future__ import annotations

import pandas as pd
from feature_engineering import build_features

RAW_PATH = "data/raw/supply_chain_data.csv"
SILVER_PATH = "data/processed/supply_chain_clean.csv"
GOLD_PATH = "data/processed/supply_chain_feature_store.csv"


def build_silver_layer() -> pd.DataFrame:
    df = pd.read_csv(RAW_PATH)
    df = df.drop_duplicates().copy()
    for col in ["historical_demand", "order_quantity", "inventory_on_hand", "reorder_point"]:
        df[col] = df[col].clip(lower=0)
    return df


def build_gold_layer(df: pd.DataFrame) -> pd.DataFrame:
    feature_df = build_features(df)
    return feature_df


def main() -> None:
    silver = build_silver_layer()
    silver.to_csv(SILVER_PATH, index=False)

    gold = build_gold_layer(silver)
    gold.to_csv(GOLD_PATH, index=False)

    print("Built silver layer:", silver.shape)
    print("Built gold layer:", gold.shape)
    print("In Databricks, these would map to governed bronze/silver/gold or raw/clean/curated tables under Unity Catalog.")


if __name__ == "__main__":
    main()
