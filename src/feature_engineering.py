from __future__ import annotations

import pandas as pd


def classify_lead_risk(delay: int) -> str:
    if delay <= 1:
        return "Low"
    if delay <= 4:
        return "Medium"
    return "High"


def inventory_segment(row: pd.Series) -> str:
    if row["inventory_on_hand"] < row["reorder_point"]:
        return "Critical"
    if row["inventory_on_hand"] < row["reorder_point"] * 1.5:
        return "Normal"
    return "Excess"


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["lead_time_delay"] = out["actual_lead_time_days"] - out["promised_lead_time_days"]
    out["lead_time_risk"] = out["lead_time_delay"].apply(classify_lead_risk)
    out["inventory_segment"] = out.apply(inventory_segment, axis=1)
    out["inventory_gap"] = out["inventory_on_hand"] - out["reorder_point"]
    out["demand_to_stock_ratio"] = out["historical_demand"] / (out["inventory_on_hand"] + 1)
    out["cost_risk_score"] = out["unit_cost"] * (1 + out["defect_rate"])
    return out
