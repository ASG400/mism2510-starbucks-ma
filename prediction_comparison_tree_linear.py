import warnings
# Ignore all warnings
warnings.filterwarnings("ignore")
# Reset warning filters (optional)
#warnings.resetwarnings()
# Ignore a specific warning type
#warnings.filterwarnings("ignore", category=DeprecationWarning)

import pandas as pd
from sklearn import tree
data_my = pd.read_csv('purchase4.csv')
X=data_my[['Age', 'Income', 'Year-of-Education']]
y=data_my['Purchase-Amount']
model1 = tree.DecisionTreeRegressor(random_state=100)
model1.fit(X, y)
predicted1=model1.predict(data_my[['Age', 'Income', 'Year-of-Education']])
(data_my['Purchase-Amount']-predicted1)**2
print("Tree total error square",((data_my['Purchase-Amount']-predicted1)**2).sum())

from sklearn.linear_model import LinearRegression
X=data_my[['Age', 'Income', 'Year-of-Education']]
y=data_my['Purchase-Amount']
model2 = LinearRegression()
model2.fit(X, y)
predicted2=model2.predict(data_my[['Age', 'Income', 'Year-of-Education']])
(data_my['Purchase-Amount']-predicted2)**2
print("Linear Regression total error square",((data_my['Purchase-Amount']-predicted2)**2).sum())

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

X=train[['Age', 'Income', 'Year-of-Education']]
y=train['Purchase-Amount']
clf = tree.DecisionTreeRegressor(random_state=100)
clf.fit(X, y)
predicted3=clf.predict(test[['Age', 'Income', 'Year-of-Education']])
(test['Purchase-Amount']-predicted3)**2
total_err_squ3=((test['Purchase-Amount']-predicted3)**2).sum()
num_records3=((test['Purchase-Amount']-predicted3)**2).count()
print("Tree test set average error square ",total_err_squ3/num_records3)

X=train[['Age', 'Income', 'Year-of-Education']]
y=train['Purchase-Amount']
clf = LinearRegression()
clf.fit(X, y)
predicted4=clf.predict(test[['Age', 'Income', 'Year-of-Education']])
(test['Purchase-Amount']-predicted4)**2
total_err_squ4=((test['Purchase-Amount']-predicted4)**2).sum()
num_records4=((test['Purchase-Amount']-predicted4)**2).count()
print("Linear Regression test set average error square",total_err_squ4/num_records4)









