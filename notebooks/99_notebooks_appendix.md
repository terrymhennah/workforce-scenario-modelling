# Notebooks Appendix

A reference guide to all notebooks in this project, their purpose, inputs, and outputs.

---

## 00 · Data Exploration (`00_data_exploration.ipynb`)

**Purpose:** Load the raw dataset, inspect its structure, assess data quality, and produce initial summary statistics and distributions.

**Inputs:**
- `data/raw/workforce_scenario_dataset_2025.csv`

**Outputs:**
- `artefacts/figures/eda_distributions.png`
- Console: schema validation, missing value report, categorical value counts

**Key steps:**
1. Load raw CSV via `data_loader.py`
2. Validate schema
3. Inspect dtypes, missing values, and duplicates
4. Summarise categorical columns
5. Plot demand and supply distributions
6. Plot average demand vs supply by job family

---

## 01 · Feature Engineering (`01_feature_engineering.ipynb`)

**Purpose:** Clean the raw data, parse the attrition rate, and derive the workforce gap columns used throughout the analysis.

**Inputs:**
- `data/raw/workforce_scenario_dataset_2025.csv`

**Outputs:**
- `data/processed/cleaned_data.csv`
- `data/processed/aggregated_demand_supply.csv`
- `artefacts/gap_analysis.csv`

**Key steps:**
1. Parse attrition rate from `"16%"` string to `0.16` float
2. Calculate raw workforce gap: `Demand − Supply`
3. Calculate attrition-adjusted supply: `Supply × (1 − Attrition Rate)`
4. Calculate attrition-adjusted gap: `Demand − Adjusted Supply`
5. Aggregate by Year, Job Family, and Location
6. Export all processed files

---

## 02 · Model Training (`02_model_training.ipynb`)

**Purpose:** Train a Random Forest Regressor to predict attrition-adjusted workforce gaps. Evaluate performance via hold-out test set and 5-fold cross-validation.

**Inputs:**
- `data/processed/cleaned_data.csv`

**Outputs:**
- `artefacts/models/final_model.pkl`
- `artefacts/figures/predicted_vs_actual.png`
- `artefacts/figures/feature_importance.png`
- Console: MAE, RMSE, R², cross-validation scores

**Key steps:**
1. Label-encode categorical features
2. 80/20 train/test split (random seed 42)
3. Train Random Forest (200 estimators, max depth 10)
4. Evaluate on test set: MAE, RMSE, R²
5. 5-fold cross-validation
6. Plot predicted vs actual and feature importances
7. Serialise model to `.pkl`

**Results:** MAE = 2.073 · RMSE = 2.542 · R² = 0.995 · CV R² = 0.994

---

## 03 · Visualisation (`03_visualisation.ipynb`)

**Purpose:** Produce the full suite of analytical charts for reporting: trend lines, bar charts, heatmaps, and supplementary plots.

**Inputs:**
- `data/processed/cleaned_data.csv`
- `data/processed/aggregated_demand_supply.csv`

**Outputs:**
- `artefacts/figures/trend_line_plots.png`
- `artefacts/figures/bar_charts.png`
- `artefacts/figures/heatmaps.png`
- `artefacts/figures/demand_vs_supply_by_year.png`
- `artefacts/figures/top_shortage_combinations.png`

**Key steps:**
1. Faceted line plots of attrition-adjusted gap by job family (2024–2028)
2. Grouped bar chart of total gap by location and year
3. Heatmap of average gap by job family × skill
4. Dual-axis chart of demand vs adjusted supply with total gap overlay
5. Horizontal bar chart of top 10 shortage combinations

---

## Running Order

Run notebooks sequentially. Each notebook depends on outputs from the prior one:

```
00_data_exploration.ipynb
        ↓
01_feature_engineering.ipynb   (generates cleaned_data.csv)
        ↓
02_model_training.ipynb        (reads cleaned_data.csv)
        ↓
03_visualisation.ipynb         (reads cleaned_data.csv + aggregated_demand_supply.csv)
```
