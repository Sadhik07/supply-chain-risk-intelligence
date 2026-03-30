from __future__ import annotations

import os
import sys
import pandas as pd
import streamlit as st

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
from feature_engineering import build_features
from genai_assistant import answer_question

DATA_PATH = "data/raw/supply_chain_data.csv"

st.set_page_config(page_title="Supply Chain Risk Intelligence", layout="wide")
st.title("Supply Chain Risk Intelligence Platform")
st.caption("Portfolio project for manufacturing / supply chain analytics and Databricks-style ML workflows")

if os.path.exists(DATA_PATH):
    df = build_features(pd.read_csv(DATA_PATH))
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Avg Demand", f"{df['historical_demand'].mean():.1f}")
    col2.metric("Avg Lead Time", f"{df['actual_lead_time_days'].mean():.1f} days")
    col3.metric("Stockout Rate", f"{df['stockout_flag'].mean()*100:.1f}%")
    col4.metric("High Risk Orders", f"{(df['lead_time_risk']=='High').sum()}")

    st.subheader("Sample Data")
    st.dataframe(df.head(20))

    st.subheader("Ops Assistant")
    q = st.text_input("Ask a question", "Which suppliers are high risk this week?")
    if st.button("Get Answer"):
        st.success(answer_question(q))
else:
    st.warning("Run `python src/generate_data.py` first to create sample data.")
