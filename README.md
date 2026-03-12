# Workforce Scenario Modelling

A structured, end-to-end data science project that projects workforce gaps over a 5-year period (2024–2028), segmented by job family, location, and skill. The analysis incorporates annual attrition into supply projections and uses a trained predictive model to support strategic workforce planning decisions.

---

## Project Overview

| Attribute | Detail |
|-----------|--------|
| **Dataset** | 1,000 records · 5 years · 6 job families · 3 locations · 7 skills |
| **Model** | Random Forest Regressor |
| **Target** | Attrition-Adjusted Workforce Gap |
| **MAE** | 2.073 headcount |
| **R²** | 0.995 (test set) · 0.994 (5-fold CV mean) |
| **Language** | Python 3.11 |
| **Key Libraries** | pandas · scikit-learn · matplotlib · seaborn |

---

## Key Findings

- The total attrition-adjusted workforce gap grows from **2,031 in 2024** to **2,597 in 2028** — a **27.9% deterioration** across the projection period.
- **Engineering** and **Data Science** face the most acute and persistent shortages, particularly in **Python**, **SQL**, and **Leadership** skills.
- **Edinburgh Operations and Marketing** exhibit projected surpluses, presenting reskilling and redeployment opportunities.
- Attrition reduces effective supply by approximately **16% on average**, making it the single largest driver of gap widening.

---

## Project Structure

```
workforce-scenario-modelling/
├── .gitignore
├── README.md
├── data/
│   ├── raw/
│   │   └── workforce_scenario_dataset_2025.csv
│   ├── processed/
│   │   ├── cleaned_data.csv
│   │   └── aggregated_demand_supply.csv
│   └── descriptions/
│       └── data_schema.md
├── notebooks/
│   ├── 00_data_exploration.ipynb
│   ├── 01_feature_engineering.ipynb
│   ├── 02_model_training.ipynb
│   ├── 03_visualisation.ipynb
│   └── 99_notebooks_appendix.md
├── artefacts/
│   ├── figures/
│   │   ├── trend_line_plots.png
│   │   ├── bar_charts.png
│   │   ├── heatmaps.png
│   │   ├── demand_vs_supply_by_year.png
│   │   ├── top_shortage_combinations.png
│   │   ├── feature_importance.png
│   │   ├── predicted_vs_actual.png
│   │   └── eda_distributions.png
│   ├── models/
│   │   └── final_model.pkl
│   └── gap_analysis.csv
├── src/
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── attrition_model.py
│   ├── visualisation_utils.py
│   └── gap_calculator.py
├── reports/
│   └── findings.md
└── docs/
    └── task_brief.docx
```

---

## Methodology

### 1. Data Cleaning
Raw attrition rates (e.g. `"16%"`) are parsed to floats and column types enforced. No missing values were identified in the dataset.

### 2. Workforce Gap Calculation

```
Raw Gap              = Projected Demand − Projected Supply
Adjusted Supply      = Projected Supply × (1 − Attrition Rate)
Attrition-Adj. Gap   = Projected Demand − Adjusted Supply
```

A positive value indicates a **shortage**; a negative value indicates a **surplus**.

### 3. Predictive Modelling
A Random Forest Regressor is trained on encoded features to predict the attrition-adjusted gap. The model is validated via an 80/20 train/test split and 5-fold cross-validation.

### 4. Visualisation
All charts are saved at 300 DPI to `artefacts/figures/`. The suite includes trend lines, grouped bar charts, heatmaps, and supplementary gap decomposition plots.

---

## Getting Started

### Prerequisites

```bash
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
```

### Run Notebooks in Order

```bash
cd notebooks/
jupyter notebook
```

Open and run cells sequentially:

1. `00_data_exploration.ipynb`
2. `01_feature_engineering.ipynb`
3. `02_model_training.ipynb`
4. `03_visualisation.ipynb`

---

## Model Performance

| Metric | Value |
|--------|-------|
| Mean Absolute Error (MAE) | 2.073 headcount |
| Root Mean Squared Error (RMSE) | 2.542 headcount |
| R² Score (test set) | 0.995 |
| R² Score (5-fold CV mean) | 0.994 |

The high R² reflects the structured nature of the scenario dataset. In production, performance should be validated against real headcount data with additional sources of noise.

---

## Visualisations

### Workforce Gap Trend by Job Family
![Trend Line Plots](artefacts/figures/trend_line_plots.png)

### Total Gap by Location and Year
![Bar Charts](artefacts/figures/bar_charts.png)

### Average Gap by Job Family and Skill
![Heatmap](artefacts/figures/heatmaps.png)

---

## About

**Terry Manu Hennah** is the founder of WebIQ Analytics, a UK marketing measurement consultancy specialising in Marketing Mix Modelling, Analytics Engineering, and CRO. He holds an MSc in Data Science (UWE Bristol, in progress) and serves as Lead Data Analyst & Optimisation Strategist at Inviqa (Havas Group).

- 🌐 Portfolio: [terrymanu.com](https://terrymanu.com)
- 💼 Consultancy: [webiqanalytics.com](https://webiqanalytics.com)
- 📧 Contact: [terry.hennah@webiqanalytics.com](mailto:terry.hennah@webiqanalytics.com)
- 📅 Book a call: [calendly.com/webiqanalytics/30min](https://calendly.com/webiqanalytics/30min)

---

*Project completed as part of a workforce planning technical assessment. Built and documented to professional portfolio standard.*
