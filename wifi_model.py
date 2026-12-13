"""Reproducible survey model and non-causal Wi-Fi rating scenarios."""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score, log_loss, brier_score_loss
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_DIR = Path(__file__).resolve().parent / "Airline-Wifi-Satisfaction-Analysis" / "Data"
WIFI = "Inflight wifi service"
NUMERIC = ["Age", "Flight Distance", "Departure Delay in Minutes", "Arrival Delay in Minutes"]
CATEGORICAL = [
    "Customer Type", "Type of Travel", "Class",
    "Departure/Arrival time convenient", "Ease of Online booking", "Gate location",
    "Food and drink", "Online boarding", "Seat comfort", "Inflight entertainment",
    "On-board service", "Leg room service", "Baggage handling", "Checkin service",
    "Inflight service", "Cleanliness",
]
FEATURES = NUMERIC + CATEGORICAL + [WIFI]
LABELS = {"satisfied": 1, "neutral or dissatisfied": 0}


def prepare(frame):
    """Match the notebook's applicable Wi-Fi sample and target encoding."""
    required = set(FEATURES + ["satisfaction"])
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
    data = frame.loc[frame[WIFI].isin([1, 2, 3, 4, 5])].copy()
    data["satisfied"] = data["satisfaction"].map(LABELS)
    if data.empty or data["satisfied"].isna().any():
        raise ValueError("Empty applicable sample or unexpected satisfaction label.")
    return data


def load_data(directory=DATA_DIR):
    train = pd.read_csv(Path(directory) / "train.csv")
    test = pd.read_csv(Path(directory) / "test.csv")
    if train["id"].duplicated().any() or test["id"].duplicated().any():
        raise ValueError("Duplicate passenger IDs within a data split.")
    if set(train["id"]) & set(test["id"]):
        raise ValueError("Passenger IDs overlap across train and test splits.")
    return prepare(train), prepare(test)


def build_model(include_wifi=True):
    """Use the same feature encoding and regularized model as the notebook."""
    categorical = CATEGORICAL + ([WIFI] if include_wifi else [])
    numeric_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])
    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipe, NUMERIC),
        ("categorical", categorical_pipe, categorical),
    ])
    return Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(C=1.0, max_iter=2000, random_state=42)),
    ])


def fit_and_evaluate(train, test):
    """Fit on training data only; evaluate on the untouched test split."""
    results = []
    enhanced = None
    for include_wifi in (False, True):
        model = build_model(include_wifi)
        model.fit(train[FEATURES], train["satisfied"])
        probabilities = model.predict_proba(test[FEATURES])[:, 1]
        predictions = model.predict(test[FEATURES])
        results.append({
            "Model": "With Wi-Fi" if include_wifi else "Without Wi-Fi",
            "Accuracy": accuracy_score(test["satisfied"], predictions),
            "ROC-AUC": roc_auc_score(test["satisfied"], probabilities),
            "Log loss": log_loss(test["satisfied"], probabilities),
            "Brier score": brier_score_loss(test["satisfied"], probabilities),
        })
        if include_wifi:
            enhanced = model
    return enhanced, pd.DataFrame(results)


def simulate(model, segment, target=4, low_only=True):
    """Raise eligible ratings; hold all other recorded survey features fixed."""
    if target not in (3, 4, 5):
        raise ValueError("Target must be 3, 4 or 5.")
    if segment.empty:
        raise ValueError("No passengers in the selected segment.")
    original = segment[FEATURES].copy()
    modified = original.copy()
    eligible = original[WIFI] < target
    if low_only:
        eligible &= original[WIFI] <= 2
    modified.loc[eligible, WIFI] = target
    before = float(model.predict_proba(original)[:, 1].mean())
    after = float(model.predict_proba(modified)[:, 1].mean())
    return {
        "passengers": len(original),
        "affected": int(eligible.sum()),
        "observed": float(segment["satisfied"].mean()),
        "baseline": before,
        "scenario": after,
        "change_pp": (after - before) * 100,
        "difference_per_10000": (after - before) * 10000,
    }
