# -*- coding: utf-8 -*-
"""
Created on Tue Sep 29 12:31:49 2026

@author: xiaop
"""
import pandas as pd
import statsmodels.formula.api as sm
import numpy as np
my_data=pd.DataFrame({"x":[1,2,5,6],
                     "y":[70,80,90,160]
                     }) 
n=len(my_data)
formula = 'y ~ x'
lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())
#lm.predict(interval = "confidence", level = 0.99)
predictions = lm.get_prediction()
