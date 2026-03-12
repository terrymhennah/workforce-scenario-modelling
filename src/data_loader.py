"""
data_loader.py
==============
Handles loading of raw workforce dataset and basic validation.

Author: Terry Manu Hennah | WebIQ Analytics
"""

import pandas as pd
from pathlib import Path


RAW_DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "workforce_scenario_dataset_2025.csv"


def load_raw_data(path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    """
    Load the raw workforce scenario dataset from CSV.

    Parameters
    ----------
    path : Path
        File path to the raw CSV dataset.

    Returns
    -------
    pd.DataFrame
        Raw dataset as a DataFrame.
    """
    df = pd.read_csv(path)
    print(f"Loaded {len(df):,} rows from {path.name}")
    print(f"Columns: {list(df.columns)}")
    return df


def validate_schema(df: pd.DataFrame) -> bool:
    """
    Validate that expected columns are present in the dataset.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame to validate.

    Returns
    -------
    bool
        True if schema is valid, raises ValueError otherwise.
    """
    expected_columns = [
        "Year",
        "Job Family",
        "Location",
        "Skill",
        "Projected Demand",
        "Projected Supply",
        "Annual Attrition Rate (%)",
    ]
    missing = [col for col in expected_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")
    print("Schema validation passed.")
    return True
