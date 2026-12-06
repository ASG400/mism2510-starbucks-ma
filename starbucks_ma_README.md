# Starbucks MA Site-Selection Dataset — `starbucks_ma.csv`

Synthetic data for practicing a **decision tree** that predicts whether to open a
Starbucks at a candidate site. **607 rows** — each row is one candidate site,
grouped across all **14 Massachusetts counties** (30–55 sites per county).

## Target variables

| Column | Use it for | Tree type |
|---|---|---|
| `Open` (Yes/No) | "Should we open here?" | **Gini** (categorical target → `Dt_c`) |
| `ProjectedDailySales` ($) | "How much will this site sell?" | **MSE** (numerical target → `Dt_n`) |

Pick **one** as the target and use the columns below as predictors. (If you use
`Open` as the target, drop `ProjectedDailySales` from the predictors, and vice
versa — they're both outcomes, not inputs.)

## Predictor columns

| Column | Type | Meaning |
|---|---|---|
| `SiteID` | id | Unique site number — **not a predictor**, drop it |
| `County` | categorical | One of the 14 MA counties |
| `AreaType` | categorical | Urban / Suburban / Rural |
| `MedianAge` | numeric | Median age of residents near the site |
| `MedianIncome` | numeric | Median household income ($) |
| `PopDensity` | numeric | People per square mile |
| `PctCollege` | numeric | Share with a bachelor's degree or higher (0–1) |
| `DailyFootTraffic` | numeric | Commuters + pedestrians passing the site/day |
| `CompetingCafes` | numeric | Coffee shops within 1 mile |
| `NearTransit` | categorical | Next to a T stop / transit hub? (Yes/No) |

## How the label was built (so you know the real patterns)

`Open = Yes` was set from a weighted suitability score:
higher **density**, **income**, **education**, **foot traffic**, and being
**near transit** push toward Yes; an **age** near the mid-30s helps; **too many
competing cafés** (saturation) pushes toward No. A little random noise was added,
so a tree **won't** hit 100% accuracy — that's intentional and realistic.

Resulting signal (what a good tree should discover):
- **Overall:** ~31% of sites are `Open = Yes`.
- **By area:** Urban ~72% Yes, Suburban ~20%, Rural ~3%.
- **By county:** Suffolk (Boston) ~95% → Middlesex ~78% → Norfolk ~62% → …
  → Berkshire / Franklin ~0%.

## Load it

```python
import pandas as pd
data = pd.read_csv("starbucks_ma.csv")

# categorical target (Gini tree): predict Open
X = data.drop(columns=["SiteID", "Open", "ProjectedDailySales"])
y = data["Open"]
X = pd.get_dummies(X, columns=["County", "AreaType", "NearTransit"])
```
