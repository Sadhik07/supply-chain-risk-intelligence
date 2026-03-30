from __future__ import annotations

from typing import Dict

import numpy as np
from sklearn.metrics import accuracy_score, classification_report, f1_score, mean_absolute_error, mean_squared_error


def classification_metrics(y_true, y_pred) -> Dict[str, float]:
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "weighted_f1": float(f1_score(y_true, y_pred, average="weighted")),
    }


def regression_metrics(y_true, y_pred) -> Dict[str, float]:
    rmse = float(np.sqrt(mean_squared_error(y_true, y_pred)))
    mae = float(mean_absolute_error(y_true, y_pred))
    return {"rmse": rmse, "mae": mae}


def pretty_classification_report(y_true, y_pred) -> str:
    return classification_report(y_true, y_pred)
