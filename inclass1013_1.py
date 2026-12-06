import pandas as pd
from sklearn import tree
data_my = pd.read_csv('prediction_comparison_tree_linear_LaptopSales.csv')
from sklearn.linear_model import LinearRegression

import numpy as np
#this is data shuffling
df=data_my.sample(frac=1,random_state=199)
#the data is divided into 3 subsets
n_fold=3
indices = np.array_split(np.arange(len(df)), n_fold)
sp = [df.iloc[idx] for idx in indices]
#sp=np.array_split(df, n_fold)
# this is the subset 0
test=sp[0]
# this is the subset 1 + subset 2
train=data_my[~data_my.index.isin(sp[0].index)]


X=train[['RetailPrice', 'ScreenSize', 'BatteryLife', 'RAM', 'ProcessorSpeeds', 'HD']]
y=train['Sales']
clf = tree.DecisionTreeRegressor(random_state=100) 
clf.fit(X, y)
predicted3=clf.predict(test[['RetailPrice', 'ScreenSize', 'BatteryLife', 'RAM', 'ProcessorSpeeds', 'HD']])
(test['Sales']-predicted3)**2
total_err_squ3=((test['Sales']-predicted3)**2).sum()
num_records3=((test['Sales']-predicted3)**2).count()
print("Tree test set average error square ",total_err_squ3/num_records3)

X=train[['RetailPrice', 'ScreenSize', 'BatteryLife', 'RAM', 'ProcessorSpeeds', 'HD']]
y=train['Sales']
clf = LinearRegression()
clf.fit(X, y)
predicted4=clf.predict(test[['RetailPrice', 'ScreenSize', 'BatteryLife', 'RAM', 'ProcessorSpeeds', 'HD']])
(test['Sales']-predicted4)**2
total_err_squ4=((test['Sales']-predicted4)**2).sum()
num_records4=((test['Sales']-predicted4)**2).count()
print("Linear Regression test set average error square",total_err_squ4/num_records4) 

