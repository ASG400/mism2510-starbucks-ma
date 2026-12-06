import numpy as np
import matplotlib.pyplot as plt

from sklearn import tree

import pandas as pd
my_data1=pd.read_csv('purchase2.csv')
clf = tree.DecisionTreeRegressor()
X=my_data1[['Age', 'Income', 'Year-of-Education']]
y=my_data1['Purchase-Amount']
clf.fit(X, y)
fig = plt.figure(figsize=(32,14))
tree.plot_tree(clf,feature_names=X.columns,fontsize=12,filled=True)
plt.show()
clf = tree.DecisionTreeRegressor(min_impurity_decrease =700,max_depth=1,min_samples_leaf=10)
X=my_data1[['Age', 'Income', 'Year-of-Education']]
y=my_data1['Purchase-Amount']
clf.fit(X, y)
fig = plt.figure(figsize=(10,10))
tree.plot_tree(clf,feature_names=X.columns,fontsize=12,filled=True)

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
for decrease in np.arange(0, 7000,700):
    clf = tree.DecisionTreeRegressor(min_impurity_decrease =decrease)
    clf.fit(X_train, y_train)
    print("min_impurity_decrease=%f score=%f" %(decrease,clf.score(X_test, y_test)))                           

plt.show()
#inclass to calculate Gini for the whole dataset
length=len(my_data1)
N_Yes=0
N_No=0
for i in range(length):
    if my_data1.iloc[i,5]=="YES":
        N_Yes=N_Yes+1
    if my_data1.iloc[i,5]=="NO":
        N_No=N_No+1    

Gini=1-(N_Yes/length)**2-(N_No/length)**2
#inclass to calculate MSE of column "Purchase-Amount" for the whole dataset
length=len(my_data1)
average=0
MSE=0
total_sum=0
total_MSE_sum=0
for i in range(length):
    total_sum=total_sum+my_data1.iloc[i,4]
average=total_sum/length
for i in range(length):
    total_MSE_sum=total_MSE_sum+(my_data1.iloc[i,4]-average)**2
MSE=total_MSE_sum/length
#inclass to add new column to existing DataFrame
data_a=my_data1
data_a['added_column']=average #typically data_a['added_column']=0.0
total_MSE_sum=0
for i in range(length):
    total_MSE_sum=total_MSE_sum+(data_a.iloc[i,4]-data_a.iloc[i,6])**2
MSE=total_MSE_sum/length

























