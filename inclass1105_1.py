#please find if reported_usage_level affect leave
#you construct crosstabulation for  reported_usage_level and leave
#copy line 121 to 143
import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv("churn.csv")
df=data

ct = pd.crosstab(df.REPORTED_USAGE_LEVEL, df.LEAVE)
#ct = pd.crosstab(columns=df.columns)
    
ax = ct.plot(kind='bar', stacked=True, rot=0)
ax.legend(title='LEAVE', bbox_to_anchor=(1.01, 1.1), loc='upper left')

# add annotations if desired
for c in ax.containers:
    
    # set the bar label
    ax.bar_label(c, label_type='center')
    


plt.show()
#copy line 145 to 167
#please find if OVERAGE affect leave
#you construct crosstabulation for  OVERAGE and leave

import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv("churn.csv")
df=data
df['Range'] = pd.cut(df['OVERAGE'], bins=[0, 100,340],labels=["Low OVERAGE","High OVERAGE"])
ct = pd.crosstab(df.Range, df.LEAVE)
label1=ct["LEAVE"]
label2=ct["STAY"]

#ct = pd.crosstab(columns=df.columns)
    
ax = ct.plot(kind='bar', stacked=True, rot=0)
ax.legend(title='LEAVE', bbox_to_anchor=(1, 1.02), loc='upper left')

ax.bar_label(ax.containers[0],label=label1, label_type='center')
ax.bar_label(ax.containers[1],label=label2, label_type='center')
#plt.gcf().axes[0].set_xticklabels(["111","222"])
plt.show()

