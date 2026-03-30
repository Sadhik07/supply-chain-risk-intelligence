# Supply Chain Risk Intelligence Platform

An end-to-end portfolio project tailored for manufacturing, supply chain, and IT data & analytics roles. It demonstrates:

- **Databricks-style development** using modular PySpark-ready data processing patterns
- **MLflow-based experiment tracking** for classification and forecasting models
- **Unity Catalog-style governance design** documented through curated/clean feature layers
- **Copilot Studio / GenAI-style assistant workflow** for operational knowledge retrieval and exception handling
- **Classifier models** for supplier lead-time risk and inventory segmentation
- **Forecasting models** for demand planning
- **Simple monitoring** for drift-aware operations

## Business Problem
Manufacturing and supply chain teams often struggle with:
- supplier lead-time variability
- stockout risk and poor inventory prioritization
- unstable demand patterns
- fragmented operational knowledge across teams

This project simulates a practical analytics solution that helps teams forecast demand, classify supplier delay risk, segment inventory, and surface operational insights through an AI assistant pattern.

## What This Project Showcases
### 1) Databricks Development Experience
This repo includes a realistic, interview-ready example of how a project can be structured for Databricks-style development:
- `src/databricks_pipeline.py` shows a modular pipeline design
- `docs/databricks_governance_and_architecture.md` explains how PySpark, MLflow, and Unity Catalog would be used in a Databricks workspace
- `src/train_classifier_mlflow.py` and `src/train_forecasting_mlflow.py` log runs, metrics, and artifacts with MLflow

### 2) Copilot Studio / GenAI Experience
This repo also includes a lightweight operations assistant example:
- `src/genai_assistant.py` implements a rule-based assistant workflow for supply-chain and operations questions
- `docs/copilot_studio_agent_design.md` explains how this would map to Copilot Studio / agent orchestration / backend integration / fallback handling

## Project Structure
```text
supply-chain-risk-intelligence/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
│   ├── copilot_studio_agent_design.md
│   └── databricks_governance_and_architecture.md
├── models/
├── notebooks/
├── reports/
├── src/
│   ├── databricks_pipeline.py
│   ├── evaluate.py
│   ├── feature_engineering.py
│   ├── genai_assistant.py
│   ├── generate_data.py
│   ├── monitor.py
│   ├── train_classifier_mlflow.py
│   └── train_forecasting_mlflow.py
├── app.py
├── requirements.txt
└── .gitignore
```

## Core Use Cases
### A. Supplier Lead-Time Risk Classification
Predict whether a supplier order belongs to **Low**, **Medium**, or **High** delay risk.

### B. Demand Forecasting
Estimate future demand to support production planning, procurement, and capacity management.

### C. Inventory Segmentation
Segment items into **Critical**, **Normal**, and **Excess** categories based on inventory position and reorder thresholds.

### D. AI Operations Assistant
Answer common operations questions like:
- Which suppliers are high risk?
- What is the average lead-time delay?
- Which regions are seeing the most stockout pressure?
- When should the request be escalated to a human?

## Tech Stack
- Python
- pandas / NumPy
- scikit-learn
- XGBoost
- Optuna
- MLflow
- Streamlit
- joblib
- matplotlib

## How to Run
### 1. Create synthetic data
```bash
python src/generate_data.py
```

### 2. Train the classification model
```bash
python src/train_classifier_mlflow.py
```

### 3. Train the forecasting model
```bash
python src/train_forecasting_mlflow.py
```

### 4. Run the monitoring script
```bash
python src/monitor.py
```

### 5. Launch the demo app
```bash
streamlit run app.py
```


