"""
gap_calculator.py
=================
Calculates workforce gaps and produces an aggregated demand/supply summary.

Workforce Gap = Projected Demand - Attrition-Adjusted Supply

A positive gap indicates a shortage; a negative gap indicates a surplus.

Author: Terry Manu Hennah | WebIQ Analytics
"""

import pandas as pd
from pathlib import Path


PROCESSED_PATH = Path(__file__).resolve().parents[1] / "data" / "processed"
ARTEFACTS_PATH = Path(__file__).resolve().parents[1] / "artefacts"


def calculate_gap(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate the raw workforce gap (Demand - Supply) per row.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset.

    Returns
    -------
    pd.DataFrame
        Dataset with 'Workforce Gap' column added.
    """
    df = df.copy()
    df["Workforce Gap"] = df["Projected Demand"] - df["Projected Supply"]
    return df


def adjust_supply_for_attrition(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adjust projected supply downwards by the annual attrition rate.

    Adjusted Supply = Projected Supply * (1 - Attrition Rate)

    This reflects the realistic available headcount after factoring in
    natural attrition, resignations, and retirements.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset with 'Attrition Rate' column.

    Returns
    -------
    pd.DataFrame
        Dataset with 'Adjusted Supply' and 'Attrition-Adjusted Gap' columns.
    """
    df = df.copy()
    df["Adjusted Supply"] = df["Projected Supply"] * (1 - df["Attrition Rate"])
    df["Attrition-Adjusted Gap"] = df["Projected Demand"] - df["Adjusted Supply"]
    # Round for readability
    df["Adjusted Supply"] = df["Adjusted Supply"].round(1)
    df["Attrition-Adjusted Gap"] = df["Attrition-Adjusted Gap"].round(1)
    return df


def aggregate_demand_supply(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate demand, supply, and gap by Year, Job Family, and Location.

    Parameters
    ----------
    df : pd.DataFrame
        Dataset with gap columns calculated.

    Returns
    -------
    pd.DataFrame
        Aggregated summary.
    """
    agg = (
        df.groupby(["Year", "Job Family", "Location"])
        .agg(
            Total_Demand=("Projected Demand", "sum"),
            Total_Supply=("Projected Supply", "sum"),
            Total_Adjusted_Supply=("Adjusted Supply", "sum"),
            Total_Gap=("Workforce Gap", "sum"),
            Total_Attrition_Adjusted_Gap=("Attrition-Adjusted Gap", "sum"),
        )
        .reset_index()
    )
    agg = agg.round(1)
    return agg


def save_gap_analysis(df: pd.DataFrame, filename: str = "gap_analysis.csv") -> None:
    """
    Save gap analysis output to artefacts/.

    Parameters
    ----------
    df : pd.DataFrame
    filename : str
    """
    ARTEFACTS_PATH.mkdir(parents=True, exist_ok=True)
    path = ARTEFACTS_PATH / filename
    df.to_csv(path, index=False)
    print(f"Gap analysis saved to {path}")


def save_aggregated(df: pd.DataFrame, filename: str = "aggregated_demand_supply.csv") -> None:
    """
    Save aggregated demand/supply summary to data/processed/.

    Parameters
    ----------
    df : pd.DataFrame
    filename : str
    """
    PROCESSED_PATH.mkdir(parents=True, exist_ok=True)
    path = PROCESSED_PATH / filename
    df.to_csv(path, index=False)
    print(f"Aggregated summary saved to {path}")
