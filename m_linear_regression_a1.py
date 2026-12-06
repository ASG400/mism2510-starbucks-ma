# -*- coding: utf-8 -*-
"""

@author: xpliu
"""
import pandas as pd
import statsmodels.formula.api as sm

my_data0 = pd.read_csv('auto.csv')
my_data1=my_data0.drop("name",axis=1)
my_data=pd.get_dummies(my_data1)
#my_data = pd.get_dummies(car_df[variables], drop_first=True)
#my_data = pd.get_dummies(car_df[variables])
#pd.set_option("display.max_columns",20)
formula = 'mpg ~cylinders+displacement+ origin_European+ origin_Japanese'

lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())

formula = 'mpg ~ cylinders+displacement+ origin_American+ origin_Japanese'

lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())

formula = 'mpg ~cylinders+displacement+  origin_American+ origin_European'

lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())
