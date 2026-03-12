"""
data_cleaner.py
===============
Cleans and prepares the raw workforce dataset for analysis.

Responsibilities:
- Parse attrition rate from string to float
- Handle missing values
- Enforce correct data types
- Export cleaned dataset to data/processed/

Author: Terry Manu Hennah | WebIQ Analytics
"""

import pandas as pd
from pathlib import Path


PROCESSED_PATH = Path(__file__).resolve().parents[1] / "data" / "processed"


def parse_attrition(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert 'Annual Attrition Rate (%)' from string (e.g. '16%') to float (e.g. 0.16).

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    df = df.copy()
    df["Attrition Rate"] = (
        df["Annual Attrition Rate (%)"]
        .str.replace("%", "", regex=False)
        .astype(float) / 100
    )
    df = df.drop(columns=["Annual Attrition Rate (%)"])
    return df


def enforce_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ensure numeric columns are correctly typed and categorical columns are strings.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    df = df.copy()
    df["Year"] = df["Year"].astype(int)
    df["Projected Demand"] = df["Projected Demand"].astype(int)
    df["Projected Supply"] = df["Projected Supply"].astype(int)
    df["Job Family"] = df["Job Family"].astype(str)
    df["Location"] = df["Location"].astype(str)
    df["Skill"] = df["Skill"].astype(str)
    return df


def handle_missing(df: pd.DataFrame) -> pd.DataFrame:
    """
    Report and drop rows with missing values.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    missing_count = df.isnull().sum().sum()
    if missing_count > 0:
        print(f"Warning: {missing_count} missing values detected. Dropping affected rows.")
        df = df.dropna()
    else:
        print("No missing values detected.")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """
    Run the full cleaning pipeline.

    Parameters
    ----------
    df : pd.DataFrame
        Raw dataset.

    Returns
    -------
    pd.DataFrame
        Cleaned dataset.
    """
    df = handle_missing(df)
    df = parse_attrition(df)
    df = enforce_dtypes(df)
    print(f"Cleaning complete. Shape: {df.shape}")
    return df


def save_cleaned(df: pd.DataFrame, filename: str = "cleaned_data.csv") -> None:
    """
    Save the cleaned dataset to data/processed/.

    Parameters
    ----------
    df : pd.DataFrame
    filename : str
    """
    PROCESSED_PATH.mkdir(parents=True, exist_ok=True)
    path = PROCESSED_PATH / filename
    df.to_csv(path, index=False)
    print(f"Cleaned data saved to {path}")
