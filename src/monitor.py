from __future__ import annotations

import pandas as pd
from feature_engineering import build_features

DATA_PATH = "data/raw/supply_chain_data.csv"


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df = build_features(df)

    summary = {
        "avg_demand": round(df["historical_demand"].mean(), 2),
        "avg_actual_lead_time": round(df["actual_lead_time_days"].mean(), 2),
        "avg_defect_rate": round(df["defect_rate"].mean(), 4),
        "high_risk_supplier_share": round((df["lead_time_risk"] == "High").mean(), 4),
        "stockout_rate": round(df["stockout_flag"].mean(), 4),
    }

    print("Monitoring Summary")
    print("------------------")
    for k, v in summary.items():
        print(f"{k}: {v}")

    region_summary = df.groupby("region")[["historical_demand", "actual_lead_time_days", "stockout_flag"]].mean()
    print("\nRegional Averages")
    print(region_summary)


if __name__ == "__main__":
    main()
