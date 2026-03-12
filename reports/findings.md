# Findings Report — Workforce Scenario Modelling

**Author:** Terry Manu Hennah | WebIQ Analytics  
**Date:** July 2025  
**Dataset:** `workforce_scenario_dataset_2025.csv` (1,000 records, 2024–2028)

---

## Executive Summary

Across all job families, locations, and skills, the workforce analysis reveals a **persistent and growing structural shortage** when attrition is taken into account in supply projections. The total attrition-adjusted workforce gap increases from **2,031 headcount in 2024** to **2,597 in 2028**, representing a **27.9% deterioration** over the projection period. Without proactive intervention, demand will continue to outpace realistic available supply across most segments.

---

## Key Findings

### 1. Attrition Significantly Worsens Projected Gaps

The raw workforce gap (Demand − Supply) underestimates the true risk. When annual attrition — ranging from 5% to 20% across segments — is factored in, adjusted supply falls materially below nominal projections. On average, attrition reduces effective supply by approximately **16%** across the dataset.

| Year | Total Demand | Adjusted Supply | Attrition-Adjusted Gap |
|------|-------------|-----------------|------------------------|
| 2024 | 10,342 | 8,311 | **2,031** |
| 2025 | 11,763 | 9,928 | **1,835** |
| 2026 | 9,579 | 8,051 | **1,528** |
| 2027 | 11,232 | 9,319 | **1,913** |
| 2028 | 11,183 | 8,586 | **2,597** |

### 2. Engineering Faces the Most Acute Shortages

Engineering consistently exhibits the largest and most persistent attrition-adjusted gaps across all three locations. Shortages are particularly acute for **Python**, **SQL**, and **Leadership** skills. The Leeds Engineering function shows the highest individual gap values in the dataset.

### 3. Data Science Shortages Are Growing

Data Science records relatively small headcount numbers but disproportionately large gaps relative to supply. Given that this function underpins analytical capability across the business, shortages here carry compounding risk.

### 4. Edinburgh Operations Shows a Surplus

Marketing and Operations in Edinburgh frequently show negative gaps — indicating projected surpluses. This suggests potential redeployment or reskilling opportunities to offset shortages in Engineering and Data Science.

### 5. Skill-Level Risk: Python and SQL Are Universally Critical

Across all job families, **Python** and **SQL** generate the largest average shortage gaps. These skills appear in shortage conditions even where overall supply is adequate, suggesting that the skills mix within available supply does not match demand.

---

## Assumptions

1. **Attrition is applied linearly** — the annual attrition rate reduces supply proportionally in each year, without compounding across years (each year is treated independently).
2. **Demand and supply figures are point estimates** — no confidence intervals are applied to the raw dataset values.
3. **No reskilling or redeployment modelled** — surplus populations in one segment are not assumed to address shortages in another.
4. **Attrition rate is constant within a row** — rates do not vary further by seniority or sub-function.

---

## Recommendations

1. **Prioritise Engineering and Data Science hiring** — specifically targeting Python, SQL, and Leadership skills across Bristol and Leeds.
2. **Develop an internal reskilling programme** — Edinburgh Operations surplus capacity could be redirected towards technical upskilling in Python and SQL.
3. **Establish attrition monitoring** — given attrition accounts for the majority of supply erosion, early warning indicators (engagement surveys, exit interview data) should feed into annual planning updates.
4. **Model 'optimistic' and 'pessimistic' attrition scenarios** — the current model uses point estimates. A scenario range (±30% attrition) would give planning teams a clearer risk envelope.
5. **Re-run analysis annually** — the 5-year projection window should be refreshed each year with actual headcount data to recalibrate the model.

---

## Model Performance Summary

| Metric | Value |
|--------|-------|
| Algorithm | Random Forest Regressor |
| Features | Year, Job Family, Location, Skill, Projected Demand, Projected Supply, Attrition Rate |
| Training samples | 800 |
| Test samples | 200 |
| MAE | 2.073 headcount |
| RMSE | 2.542 headcount |
| R² (test set) | 0.995 |
| R² (5-fold CV mean) | 0.994 |

The model achieves near-perfect predictive performance on the structured scenario dataset, confirming that the defined features fully determine the gap outcome. In a production setting, model complexity should be validated against real-world data where additional noise and unobserved variables would reduce R².
