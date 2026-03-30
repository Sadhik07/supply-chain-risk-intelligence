# Databricks Governance and Architecture Notes

## Objective
This document explains how the project maps to a Databricks-oriented enterprise workflow.

## Logical Data Layers
### 1. Raw Layer
Landing zone for source records from ERP, supplier systems, manufacturing events, and operational logs.

### 2. Cleaned / Silver Layer
Standardized schemas, null handling, type normalization, and business-rule validation.

### 3. Curated / Gold Layer
Feature-ready datasets for:
- supplier lead-time risk classification
- demand forecasting
- inventory segmentation

## Unity Catalog Mapping
In a Databricks implementation, Unity Catalog would be used to:
- manage dataset ownership and permissions
- enforce table-level and column-level governance
- standardize schemas across teams
- reduce duplicate feature engineering effort
- improve lineage and auditability

## Why This Helps Scalability
- governed feature reuse reduces repeated transformations
- consistent schemas reduce training-serving mismatches
- central access control improves collaboration
- curated datasets make model pipelines easier to scale across regions / plants / suppliers

## MLflow Role
MLflow would be used to:
- log experiments and hyperparameters
- compare runs across models
- track metrics like accuracy, F1, MAE, RMSE
- store model artifacts
- support reproducibility for production promotion

## Business Impact
A governed Databricks workflow supports:
- faster model iteration
- better data trust
- easier collaboration across data science, supply chain, and IT
- more scalable productionization
