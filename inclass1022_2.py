import pandas as pd
import matplotlib.pyplot as plt
##Exercise plot 1) separated chart 2)stacked bar chart 3)Side-by-Side Bar Chart
data=pd.DataFrame({"Grade":['A','B','C','D'],
                   "Class 1":[5, 10, 7, 2],
                   "Class 2":[15, 25, 10, 5],
                   "Class 3":[8, 14, 7, 4],
                   "Class 4":[9, 16, 5, 3]}
                  )

fig, ax = plt.subplots(2, 2, figsize=(12, 10))

# Plot the first bar chart
ax[0,0].bar(data["Grade"], data["Class 1"], color='blue', label='Column 1')
ax[0,0].set_title('Chart 1: Column 1')
ax[0,0].set_ylabel('Values')
ax[0,0].legend()

ax[0,1].bar(data["Grade"], data["Class 2"], color='blue', label='Column 2')
ax[0,1].set_title('Chart 1: Column 1')
ax[0,1].set_ylabel('Values')
ax[0,1].legend()

ax[1,0].bar(data["Grade"], data["Class 3"], color='blue', label='Column 3')
ax[1,0].set_title('Chart 1: Column 1')
ax[1,0].set_ylabel('Values')
ax[1,0].legend()

# Plot the second bar chart
ax[1,1].bar(data["Grade"], data["Class 4"], color='orange', label='Column 4')
ax[1,1].set_title('Chart 2: Column 4')
ax[1,1].set_ylabel('Values')
ax[1,1].legend()

# Add a main title for the entire figure
fig.suptitle('Separated Charts', fontsize=16)

# Adjust layout to prevent overlap
plt.tight_layout()

# Display the charts
plt.show()

#stacked bar chart
import matplotlib.pyplot as plt
import pandas as pd

data=pd.DataFrame({"Grade":['A','B','C','D'],
                   "Class 1":[5, 10, 7, 2],
                   "Class 2":[15, 25, 10, 5],
                   "Class 3":[8, 14, 7, 4],
                   "Class 4":[9, 16, 5, 3]}
                  )


# Create a figure and axis
fig, ax = plt.subplots(figsize=(8, 5))

# Plot the stacked bar chart
ax.bar(data["Grade"], data["Class 1"], label='Column 1', color='blue')
ax.bar(data["Grade"], data["Class 2"], bottom=data["Class 1"], label='Column 2', color='orange')
ax.bar(data["Grade"], data["Class 3"], bottom=data["Class 1"] + data["Class 2"], label='Column 3',
       color='green')
ax.bar(data["Grade"], data["Class 4"], bottom=data["Class 1"] + data["Class 2"]+data["Class 3"], label='Column 3',
       color='red')

# Add labels, title, and legend
ax.set_xlabel('Grade')
ax.set_ylabel('Values')
ax.set_title('Stacked Bar Chart ')
ax.legend()

# Display the chart
plt.tight_layout()
plt.show()
#side-by-side bar chart

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
data=pd.DataFrame({"Grade":['A','B','C','D'],
                   "Class 1":[5, 10, 7, 2],
                   "Class 2":[15, 25, 10, 5],
                   "Class 3":[8, 14, 7, 4],
                   "Class 4":[9, 16, 5, 3]}
                  )

# Set the width of the bars
bar_width = 0.2

# Create an array for the x-axis positions
x = np.arange(len(data["Grade"]))

# Create a figure and axis
fig, ax = plt.subplots(figsize=(10, 6))

# Plot the bars for each dataset
ax.bar(x - bar_width, data["Class 1"], width=bar_width, label='Column 1', color='blue')
ax.bar(x, data["Class 2"], width=bar_width, label='Column 2', color='orange')
ax.bar(x + bar_width, data["Class 3"], width=bar_width, label='Column 3', color='green')
ax.bar(x + bar_width+bar_width, data["Class 4"], width=bar_width, label='Column 3', color='red')

# Add labels, title, and legend
ax.set_xlabel('Grade')
ax.set_ylabel('Values')
ax.set_title('Side-by-Side Bar Chart in One Plot')
ax.set_xticks(x)  # Set x-axis ticks to the center of the grouped bars
ax.set_xticklabels(data["Grade"])  # Set x-axis labels
ax.legend()

# Display the chart
plt.tight_layout()
plt.show()
