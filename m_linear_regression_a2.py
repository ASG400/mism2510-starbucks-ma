# -*- coding: utf-8 -*-
"""

@author: xpliu
"""
import pandas as pd
import statsmodels.formula.api as sm

my_data = pd.read_csv('Advertising.csv')

pd.set_option("display.max_columns",20)
formula = 'Sales~TV+Radio+Newspaper'

lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())

formula = 'Sales ~ TV*Radio*Newspaper*TV'

lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())

'''
from sklearn.preprocessing import PolynomialFeatures
p = PolynomialFeatures(degree=2).fit(my_data)
print (p.get_feature_names(my_data.columns))
features = pd.DataFrame(p.transform(my_data), columns=p.get_feature_names(my_data.columns))
print (features)#X2.columns = my_data.columns
formula = 'Sales ~ .'

lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())
'''
#my_data["TV_Radio"]=my_data["TV"]*my_data["Radio"]

#230.1*37.8



