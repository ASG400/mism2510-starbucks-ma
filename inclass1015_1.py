import numpy as np
import pandas as pd
from sklearn import tree
bank_df = pd.read_csv('UniversalBank20.csv')
y = bank_df['CreditCard']
X = bank_df.drop(columns=['CreditCard'])
#this is data shuffling
df=bank_df.sample(frac=1,random_state=191)
#the data is divided into 2 subsets
n_fold=2
indices = np.array_split(np.arange(len(df)), n_fold)
sp = [df.iloc[idx] for idx in indices]


# this is the subset 0
test=sp[0]
# this is the subset 1 + subset 2
#train=df[~df.index.isin(sp[0].index)]
train=sp[1]


X=train[['Age', 'Income', 'Experience']]
y=train['CreditCard']
clf = tree.DecisionTreeClassifier(random_state=100,min_samples_leaf=3)
clf.fit(X, y)
test["predicted"]=clf.predict(test[['Age', 'Income', 'Experience']])

length=len(test)
actual_1=0
predicted_1=0
for i in range(length):
    if test.iloc[i,3]==1:
        actual_1=actual_1+1
        if test.iloc[i,4]==1:
            predicted_1=predicted_1+1

TPR=predicted_1/actual_1
#inclass: please calculate FPR
length=len(test)
n_actual_0=0
n_predicted_01=0
for i in range(length):
    if test.iloc[i,3]==0:
        n_actual_0=n_actual_0+1
        if test.iloc[i,4]==1:
            n_predicted_01=n_predicted_01+1

FPR=n_actual_0/n_predicted_01



