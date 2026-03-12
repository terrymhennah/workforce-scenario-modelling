"""
visualisation_utils.py
======================
Reusable charting functions for workforce scenario analysis.

All figures are saved to artefacts/figures/ in PNG format at 300 DPI.

Author: Terry Manu Hennah | WebIQ Analytics
"""

import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path


FIGURES_PATH = Path(__file__).resolve().parents[1] / "artefacts" / "figures"
FIGURES_PATH.mkdir(parents=True, exist_ok=True)

# Global style
sns.set_theme(style="whitegrid", palette="muted")
PALETTE = sns.color_palette("muted")

TITLE_FONT = {"fontsize": 13, "fontweight": "bold", "pad": 12}
LABEL_FONT = {"fontsize": 10}


def save_figure(fig: plt.Figure, filename: str) -> None:
    """Save a matplotlib figure to artefacts/figures/."""
    path = FIGURES_PATH / filename
    fig.savefig(path, dpi=300, bbox_inches="tight")
    print(f"Figure saved: {path}")
    plt.close(fig)


def plot_gap_trend_by_job_family(df: pd.DataFrame) -> None:
    """
    Line plot: Attrition-adjusted workforce gap by year, faceted by job family.

    Parameters
    ----------
    df : pd.DataFrame
        Dataset with 'Attrition-Adjusted Gap' column.
    """
    summary = (
        df.groupby(["Year", "Job Family"])["Attrition-Adjusted Gap"]
        .sum()
        .reset_index()
    )

    job_families = summary["Job Family"].unique()
    n = len(job_families)
    fig, axes = plt.subplots(2, 3, figsize=(14, 8), sharey=False)
    axes = axes.flatten()

    for i, jf in enumerate(sorted(job_families)):
        ax = axes[i]
        data = summary[summary["Job Family"] == jf]
        ax.plot(data["Year"], data["Attrition-Adjusted Gap"], marker="o", linewidth=2, color=PALETTE[i])
        ax.axhline(0, color="grey", linestyle="--", linewidth=0.8)
        ax.set_title(jf, **TITLE_FONT)
        ax.set_xlabel("Year", **LABEL_FONT)
        ax.set_ylabel("Gap (Headcount)", **LABEL_FONT)
        ax.set_xticks(data["Year"].unique())

    fig.suptitle("Workforce Gap Trend by Job Family (Attrition-Adjusted)", fontsize=14, fontweight="bold", y=1.01)
    plt.tight_layout()
    save_figure(fig, "trend_line_plots.png")


def plot_gap_by_location(df: pd.DataFrame) -> None:
    """
    Grouped bar chart: Total attrition-adjusted gap by location and year.

    Parameters
    ----------
    df : pd.DataFrame
    """
    summary = (
        df.groupby(["Year", "Location"])["Attrition-Adjusted Gap"]
        .sum()
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(12, 6))
    locations = summary["Location"].unique()
    years = sorted(summary["Year"].unique())
    x = np.arange(len(years))
    width = 0.25

    for i, loc in enumerate(sorted(locations)):
        vals = [
            summary[(summary["Year"] == yr) & (summary["Location"] == loc)]["Attrition-Adjusted Gap"].sum()
            for yr in years
        ]
        ax.bar(x + i * width, vals, width, label=loc, color=PALETTE[i])

    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_xticks(x + width)
    ax.set_xticklabels(years)
    ax.set_xlabel("Year", **LABEL_FONT)
    ax.set_ylabel("Total Workforce Gap (Headcount)", **LABEL_FONT)
    ax.set_title("Total Attrition-Adjusted Workforce Gap by Location and Year", **TITLE_FONT)
    ax.legend(title="Location")
    plt.tight_layout()
    save_figure(fig, "bar_charts.png")


def plot_gap_heatmap(df: pd.DataFrame) -> None:
    """
    Heatmap: Average attrition-adjusted gap by job family and skill.

    Parameters
    ----------
    df : pd.DataFrame
    """
    pivot = df.pivot_table(
        values="Attrition-Adjusted Gap",
        index="Job Family",
        columns="Skill",
        aggfunc="mean",
    ).round(1)

    fig, ax = plt.subplots(figsize=(12, 6))
    sns.heatmap(
        pivot,
        annot=True,
        fmt=".1f",
        cmap="RdYlGn_r",
        center=0,
        linewidths=0.5,
        ax=ax,
        cbar_kws={"label": "Avg Gap (Headcount)"},
    )
    ax.set_title("Average Workforce Gap by Job Family and Skill", **TITLE_FONT)
    ax.set_xlabel("Skill", **LABEL_FONT)
    ax.set_ylabel("Job Family", **LABEL_FONT)
    plt.tight_layout()
    save_figure(fig, "heatmaps.png")


def plot_feature_importance(importance_df: pd.DataFrame) -> None:
    """
    Horizontal bar chart: Model feature importances.

    Parameters
    ----------
    importance_df : pd.DataFrame
        DataFrame with 'Feature' and 'Importance' columns.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(importance_df["Feature"], importance_df["Importance"], color=PALETTE[0])
    ax.set_xlabel("Importance Score", **LABEL_FONT)
    ax.set_title("Random Forest Feature Importances", **TITLE_FONT)
    ax.invert_yaxis()
    plt.tight_layout()
    save_figure(fig, "feature_importance.png")
