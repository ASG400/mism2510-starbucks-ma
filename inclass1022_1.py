#inclass modify the following code to plot 2x2 with data
'''
data=pd.DataFrame({"Class":['C1','C2','C3','C4'],
                   "G1":[10, 20, 30, 40],
                   "G2":[15, 25, 20, 20],
                   "G3":[11, 12, 15, 35],
                   "G4":[1, 2, 3, 4]
                   })
'''
import matplotlib.pyplot as plt
import pandas as pd

data=pd.DataFrame({"Class":['C1','C2','C3','C4'],
                   "G1":[10, 20, 30, 40],
                   "G2":[15, 25, 20, 20],
                   "G3":[11, 12, 15, 35],
                   "G4":[1, 2, 3, 4]
                   })

# Create a figure with two subplots side by side
fig, ax = plt.subplots(2, 2, figsize=(12, 10))

# Plot the first bar chart
ax[0,0].bar(data["Class"], data["G1"], color='blue', label='Column 1')
ax[0,0].set_title('Chart 1: Column 1')
ax[0,0].set_ylabel('Values')
ax[0,0].legend()

# Plot the second bar chart
ax[1,1].bar(data["Class"], data["G2"], color='orange', label='Column 2')
ax[1,1].set_title('Chart 2: Column 2')
ax[1,1].set_ylabel('Values')
ax[1,1].legend()

# Add a main title for the entire figure
fig.suptitle('Two Charts Charts', fontsize=16)

# Adjust layout to prevent overlap
plt.tight_layout()

# Display the charts
plt.show()