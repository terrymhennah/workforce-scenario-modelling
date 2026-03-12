# Data Schema — Workforce Scenario Dataset 2025

## File: `data/raw/workforce_scenario_dataset_2025.csv`

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| `Year` | Integer | Projection year (2024–2028) | `2025` |
| `Job Family` | String | Workforce job family category | `Engineering` |
| `Location` | String | Office/region location | `Leeds` |
| `Skill` | String | Skill type assessed | `Python` |
| `Projected Demand` | Integer | Anticipated headcount required | `100` |
| `Projected Supply` | Integer | Anticipated headcount available | `45` |
| `Annual Attrition Rate (%)` | String | Expected annual attrition as percentage string | `18%` |

## Processed Fields (added during feature engineering)

| Column | Type | Description |
|--------|------|-------------|
| `Attrition Rate` | Float | Parsed attrition rate as decimal (e.g. `0.18`) |
| `Workforce Gap` | Integer | Raw gap: `Projected Demand − Projected Supply` |
| `Adjusted Supply` | Float | Attrition-adjusted supply: `Projected Supply × (1 − Attrition Rate)` |
| `Attrition-Adjusted Gap` | Float | Gap after attrition: `Projected Demand − Adjusted Supply` |

## Categorical Values

**Job Family (6):** Finance, HR, Engineering, Marketing, Operations, Data Science

**Location (3):** Bristol, Edinburgh, Leeds

**Skill (7):** Python, SQL, Communication, Project Management, Excel, Cloud Computing, Leadership

**Year (5):** 2024, 2025, 2026, 2027, 2028

## Dataset Statistics

- **Total records:** 1,000
- **Missing values:** None
- **Attrition rate range:** 5% – 20%
- **Projected Demand range:** 10 – 100
- **Projected Supply range:** 5 – 95
