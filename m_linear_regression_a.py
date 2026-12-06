# -*- coding: utf-8 -*-
"""

@author: xpliu
"""
import pandas as pd
import statsmodels.formula.api as sm
import numpy as np

my_data = pd.read_csv('purchase5.csv')
n=len(my_data)
p=3
#my_data = pd.get_dummies(car_df[variables], drop_first=True)
#my_data = pd.get_dummies(car_df[variables])
formula = 'Purchase_Amount ~ Age+ Income+Year_of_Education'

lm = sm.ols(formula=formula, data=my_data).fit()
print(lm.summary())
#lm.predict(interval = "confidence", level = 0.99)
predictions = lm.get_prediction()
frame = predictions.summary_frame(alpha=0.05)
#predictions.summary_frame(alpha=a)
#print(frame)
pd.set_option("display.max_columns", 20)

SSE=sum((my_data["Purchase_Amount"]-lm.predict(my_data))**2)
SSR=sum((my_data["Purchase_Amount"].mean()-lm.predict(my_data))**2)



F=(SSR/(p))/(SSE/(n-p-1))
R_SQU=SSR/(SSR+SSE)
R_adj=1-(n-1)/(n-p-1)*(1-R_SQU)


AIC=n*np.log(SSE/n)+n*(1+np.log(2*3.1415))+2*(p+1)
BIC=n*np.log(SSE/n)+n*(1+np.log(2*3.1415))+np.log(n)*(p+1)

# In Class: TO manually calculate SSE

predicted=lm.predict(my_data)
(my_data.iloc[0,4]-predicted[0])**2
(my_data.iloc[0,4]-predicted[0])**2+(my_data.iloc[0,4]-predicted[0])**2
(my_data.iloc[0,4]-predicted[0])**2+(my_data.iloc[0,4]-predicted[0])**2+(my_data.iloc[0,4]-predicted[0])**2
SSE=0
for x in range(n): 
    SSE=SSE+(my_data.iloc[x,4]-predicted[x])**2 
    print(SSE) 



