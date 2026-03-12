"""
attrition_model.py
==================
Trains a regression model to predict attrition-adjusted workforce gaps.

Model: Random Forest Regressor
Target: Attrition-Adjusted Gap
Features: Year, Job Family, Location, Skill, Projected Demand, Projected Supply, Attrition Rate

The trained model is saved to artefacts/models/final_model.pkl for reproducibility.

Author: Terry Manu Hennah | WebIQ Analytics
"""

import pickle
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score


MODELS_PATH = Path(__file__).resolve().parents[1] / "artefacts" / "models"


def encode_features(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Label-encode categorical columns for model training.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    tuple[pd.DataFrame, dict]
        Encoded DataFrame and dictionary of fitted LabelEncoders.
    """
    df = df.copy()
    encoders = {}
    categorical_cols = ["Job Family", "Location", "Skill"]
    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le
    return df, encoders


def prepare_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """
    Separate features and target variable.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    tuple[pd.DataFrame, pd.Series]
        X (features) and y (target).
    """
    feature_cols = [
        "Year",
        "Job Family",
        "Location",
        "Skill",
        "Projected Demand",
        "Projected Supply",
        "Attrition Rate",
    ]
    X = df[feature_cols]
    y = df["Attrition-Adjusted Gap"]
    return X, y


def train_model(X_train: pd.DataFrame, y_train: pd.Series) -> RandomForestRegressor:
    """
    Train a Random Forest Regressor on the training data.

    Parameters
    ----------
    X_train : pd.DataFrame
    y_train : pd.Series

    Returns
    -------
    RandomForestRegressor
        Fitted model.
    """
    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=10,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)
    print("Model trained successfully.")
    return model


def evaluate_model(model: RandomForestRegressor, X_test: pd.DataFrame, y_test: pd.Series) -> dict:
    """
    Evaluate model performance on the test set.

    Parameters
    ----------
    model : RandomForestRegressor
    X_test : pd.DataFrame
    y_test : pd.Series

    Returns
    -------
    dict
        Dictionary of evaluation metrics.
    """
    y_pred = model.predict(X_test)
    metrics = {
        "MAE": round(mean_absolute_error(y_test, y_pred), 3),
        "R2": round(r2_score(y_test, y_pred), 3),
        "RMSE": round(np.sqrt(np.mean((y_test - y_pred) ** 2)), 3),
    }
    print(f"Model Evaluation: {metrics}")
    return metrics


def save_model(model: RandomForestRegressor, filename: str = "final_model.pkl") -> None:
    """
    Serialise and save the trained model to artefacts/models/.

    Parameters
    ----------
    model : RandomForestRegressor
    filename : str
    """
    MODELS_PATH.mkdir(parents=True, exist_ok=True)
    path = MODELS_PATH / filename
    with open(path, "wb") as f:
        pickle.dump(model, f)
    print(f"Model saved to {path}")


def load_model(filename: str = "final_model.pkl") -> RandomForestRegressor:
    """
    Load a previously saved model from artefacts/models/.

    Parameters
    ----------
    filename : str

    Returns
    -------
    RandomForestRegressor
    """
    path = MODELS_PATH / filename
    with open(path, "rb") as f:
        model = pickle.load(f)
    print(f"Model loaded from {path}")
    return model


def get_feature_importance(model: RandomForestRegressor, feature_names: list) -> pd.DataFrame:
    """
    Return a sorted DataFrame of feature importances.

    Parameters
    ----------
    model : RandomForestRegressor
    feature_names : list

    Returns
    -------
    pd.DataFrame
    """
    importance_df = pd.DataFrame(
        {"Feature": feature_names, "Importance": model.feature_importances_}
    ).sort_values("Importance", ascending=False)
    return importance_df
