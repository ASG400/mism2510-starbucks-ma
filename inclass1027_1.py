import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv("churn.csv")
df=data
# Calculate value counts
counts = df['COLLEGE'].value_counts()

# Plot the value counts as a bar chart
counts.plot(kind='bar', color='orange')

# Customize the plot
plt.xlabel('College')
plt.ylabel('Count')
plt.title('Value Counts of College')
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv("churn.csv")
df=data
# Calculate value counts
counts = df['REPORTED_SATISFACTION'].value_counts()

# Plot the value counts as a bar chart
counts.plot(kind='bar', color='red')

# Customize the plot
plt.xlabel('Satisfaction')
plt.ylabel('Count')
plt.title('Value Counts of Satisfaction')
plt.show()

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
data=pd.read_csv("churn.csv")
out = pd.cut(data["HOUSE"], bins=[150002,250000, 500000, 750000,1000000])#, include_lowest=True)
ax = out.value_counts(sort=False).plot.bar(rot=45, color="b", figsize=(6,4))
ax.set_xticklabels([f"{c.left} to {c.right}" for c in out.cat.categories])
plt.show()
#please plot histogram for "HANDSET_PRICE"

data["HANDSET_PRICE"].plot(kind="hist", bins=20, color="purple", edgecolor="black")

# Customize the plot
plt.xlabel("Handset Price")
plt.ylabel("Frequency")
plt.title("Histogram of Handset Price")
plt.show() 




b