from __future__ import annotations

import pandas as pd
from feature_engineering import build_features

DATA_PATH = "data/raw/supply_chain_data.csv"


def load_data() -> pd.DataFrame:
    return build_features(pd.read_csv(DATA_PATH))


def answer_question(question: str) -> str:
    q = question.lower().strip()
    df = load_data()

    if "high risk" in q and "supplier" in q:
        risky = (
            df[df["lead_time_risk"] == "High"]
            .groupby("supplier_id")
            .size()
            .sort_values(ascending=False)
            .head(5)
        )
        return "Top high-risk suppliers: " + ", ".join([f"{idx} ({val} orders)" for idx, val in risky.items()])

    if "average lead" in q or "lead time" in q:
        avg = round(df["actual_lead_time_days"].mean(), 2)
        return f"Average actual lead time is {avg} days."

    if "stockout" in q:
        region = df.groupby("region")["stockout_flag"].mean().sort_values(ascending=False).idxmax()
        return f"The region with the highest stockout pressure is {region}."

    if "escalate" in q or "exception" in q:
        return "Escalate when the request involves missing data, unsupported operational actions, or a critical supplier-delay decision."

    return "I can help with supplier risk, lead time, stockout pressure, and escalation guidance. For unsupported questions, I would route to a human reviewer."


if __name__ == "__main__":
    print("Supply Chain Ops Assistant")
    print("Type 'exit' to quit.\n")
    while True:
        user_q = input("Question: ")
        if user_q.lower() in {"exit", "quit"}:
            break
        print("Assistant:", answer_question(user_q))
