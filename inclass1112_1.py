#copy line 21 to 31 from file inclass1110_1.py (which is  on canvas)
#overall data properties
import pandas as pd
data=pd.DataFrame({"x1":[2,1,2,3],"x2":[4,1,2,2],"x3":[6,8,9,10]})
overall_sum=0.0
n=0
for i in range(3):
    for j in range(len(data)):
        overall_sum=data.iloc[j,i]+overall_sum
        n=n+1
    print(overall_sum)
overall_average=overall_sum/n
print("Overall Average=",overall_average)
overall_squared_sum=0.0
for i in range(3):
    for j in range(len(data)):
        overall_squared_sum=overall_squared_sum+(data.iloc[j,i]-overall_average)**2
variance=overall_squared_sum/(n-1)
print("Variance=",variance)
#modify the code so that it shows stacked bar chart instead of side-by-side bar chart
import matplotlib.pyplot as plt
import pandas as pd

data=pd.read_csv("churn.csv")
df=data.drop(['CONSIDERING_CHANGE_OF_PLAN','REPORTED_USAGE_LEVEL','REPORTED_SATISFACTION'
              ,'INCOME','HOUSE'], axis=1)
#df=data
fig, ax = plt.subplots(1, 1, figsize=(10, 8))
# 'mean' 'median' 'mode' 'sum' 'count' 'max' 'min' 'std' 'var'
df2=df.groupby(['LEAVE','COLLEGE']).agg('mean')

#df2 has multi index, for multi index, to get a row we use df2.loc[('STAY', 'one')]
df2.plot(ax=ax,kind='bar', stacked=True,width=.5)
ax.tick_params(axis='x', rotation=0)

ax.set_xticklabels(df2.index)
ax.set_xticklabels(["(L1)","L2","L3","L4"])
#ax.set_title('Distribution Data')
ax.set_ylabel('Average A')
ax.set_xlabel('LEAVE+COLLEGE Combination')
ax.legend(title='LEAVE', bbox_to_anchor=(1.1, 1.02), loc='upper left')
#ax.legend()
fig.suptitle('My Chart', fontsize=16)
plt.tight_layout()
plt.show()