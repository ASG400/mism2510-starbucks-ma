#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Oct  6 12:05:13 2026

@author: asg
"""

import pandas as pd
import statsmodels.formula.api as sm

my_data0 = pd.read_csv('categorical_use_Pharmaceuticals.csv')
my_data1=my_data0.drop("Median_Recommendation",axis=1)
my_data=pd.get_dummies(my_data1)
#my_data = pd.get_dummies(car_df[variables], drop_first=True)
#my_data = pd.get_dummies(car_df[variables])
#pd.set_option("display.max_columns",20)
formula = 'Market_Cap  ~ROA+Net_Profit_Margin + Location_UK'

lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())

formula = 'Market_Cap  ~ROA+Net_Profit_Margin + Location_US'
lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary()) 