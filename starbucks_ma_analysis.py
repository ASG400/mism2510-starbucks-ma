#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 17:51:25 2026

@author: asg
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import geopandas as gpd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree

# 1. Load data & prep predictors (k-1 dummies via drop_first=True)
data = pd.read_csv("starbucks_ma.csv")
counties_df = pd.read_csv("massachusetts_starbucks_locations_by_county.csv")
counties_df["County_Clean"] = counties_df["County"].str.replace(" County", "", regex=False).str.strip()

X = data.drop(columns=["SiteID", "Open", "ProjectedDailySales"])
y = (data["Open"] == "Yes").astype(int)
X_encoded = pd.get_dummies(X, columns=["County", "AreaType", "NearTransit"], drop_first=True)

# 2. Train / Test split & Decision Tree (Gini)
X_train, X_test, y_train, y_test, idx_train, idx_test = train_test_split(
    X_encoded, y, data.index, test_size=0.25, random_state=42, stratify=y
)

clf = DecisionTreeClassifier(max_depth=4, min_samples_leaf=10, random_state=42)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

# 3. Overall & County-level TPR and FPR on Test Set
test_eval = data.loc[idx_test, ["County", "AreaType", "Open"]].copy()
test_eval["actual"] = y_test.values
test_eval["predicted"] = y_pred

tp = ((test_eval["actual"] == 1) & (test_eval["predicted"] == 1)).sum()
fn = ((test_eval["actual"] == 1) & (test_eval["predicted"] == 0)).sum()
fp = ((test_eval["actual"] == 0) & (test_eval["predicted"] == 1)).sum()
tn = ((test_eval["actual"] == 0) & (test_eval["predicted"] == 0)).sum()

print(f"Overall Test TPR: {tp / (tp + fn):.4f} | FPR: {fp / (fp + tn):.4f}")

county_rows = []
for c, grp in test_eval.groupby("County"):
    act_1 = (grp["actual"] == 1).sum()
    act_0 = (grp["actual"] == 0).sum()
    c_tp = ((grp["actual"] == 1) & (grp["predicted"] == 1)).sum()
    c_fp = ((grp["actual"] == 0) & (grp["predicted"] == 1)).sum()
    county_rows.append({
        "County_Clean": c,
        "Test_Sites": len(grp),
        "Actual_Yes": act_1,
        "Pred_Yes": (grp["predicted"] == 1).sum(),
        "TPR": round(c_tp / act_1, 4) if act_1 > 0 else np.nan,
        "FPR": round(c_fp / act_0, 4) if act_0 > 0 else np.nan,
    })

summary_df = counties_df.merge(pd.DataFrame(county_rows), on="County_Clean", how="left")
print(summary_df[["County_Clean", "Starbucks_Locations_Count", "Test_Sites", "Actual_Yes", "Pred_Yes", "TPR", "FPR"]])

# 4. GeoPandas Map of MA Counties (Existing Locations)
us_counties = gpd.read_file("https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_county_20m.zip")
ma_counties = us_counties[us_counties["STATEFP"] == "25"].merge(
    summary_df, left_on="NAME", right_on="County_Clean", how="left"
)

fig, ax = plt.subplots(1, 1, figsize=(12, 8))
ma_counties.boundary.plot(ax=ax, linewidth=1, color="black")
ma_counties.plot(
    column="Starbucks_Locations_Count",
    ax=ax,
    legend=True,
    cmap="YlGn",
    missing_kwds={"color": "lightgrey"},
)
for _, row in ma_counties.iterrows():
    pt = row.geometry.centroid.coords[0]
    ax.annotate(f"{row['NAME']}\n({int(row['Starbucks_Locations_Count'])})", xy=pt, fontsize=7, ha="center")

plt.title("Massachusetts Starbucks Locations by County")
plt.tight_layout()
plt.show()