import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
data=pd.read_csv("churn.csv")
fig, ax = plt.subplots()
a_heights, a_bins = np.histogram(data['INCOME'],bins=5)
b_heights, b_bins = np.histogram(data['HOUSE'],bins=5)
width = (a_bins[1] - a_bins[0])/2
ax.bar(b_bins[:-1], b_heights, width=width, facecolor='seagreen')
ax.bar(a_bins[:-1], a_heights, width=width, facecolor='cornflowerblue')
ax.legend( ['HOUSE', 'INCOME'])
plt.show()
