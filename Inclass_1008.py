#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct  8 16:04:00 2026

@author: asg
"""

import pandas as pd
data_my = pd.read_csv('purchase4.csv') 


from sklearn.linear_model import LinearRegression
X=data_my[['Age', 'Income', 'Year-of-Education']]
y=data_my['Purchase-Amount']
model2 = LinearRegression()
model2.fit(X, y)
predicted2=model2.predict(data_my[['Age', 'Income', 'Year-of-Education']])
(data_my['Purchase-Amount']-predicted2)**2
print("Linear Regression total error square",((data_my['Purchase-Amount']-predicted2)**2).sum())

length=len(data_my)
data_my["Predicted"]=0.0 
for i in range(length): 
    data_my.iloc[i,6]= predicted2[i] 
    
Error_sum2=0
for i in range(length): 
    Error_sum2=Error_sum2+(data_my.iloc[i,4]-data_my.iloc[i,6])**2 