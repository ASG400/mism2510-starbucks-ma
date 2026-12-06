import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd

# Load a shapefile of US states
us_states = gpd.read_file('https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_state_20m.zip')
#us_states=gpd.read_file("us_map2.csv")
us_states = us_states[us_states.NAME !="Alaska"]
us_states = us_states[us_states.NAME !="Puerto Rico"]
us_states = us_states[us_states.NAME !="Hawaii"]
fig, ax = plt.subplots(1, 1, figsize=(12, 8))
us_states.boundary.plot(ax=ax, linewidth=1, color='black')
gdp_df = pd.DataFrame(
    {'State': ['California', 'Texas', 'New York', 'Florida', 'Illinois'],
    'GDP': [3000, 1800, 1700, 1200, 900]}
)
us_states = us_states.merge(gdp_df, left_on='NAME', right_on='State', how='left')
us_states.plot(column='GDP', ax=ax, legend=True, cmap='OrRd', missing_kwds={'color': 'lightgrey'})
plt.show()

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd

# Load a shapefile of US states
us_states = gpd.read_file('https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_state_20m.zip')
#us_states=gpd.read_file("us_map2.csv")
us_states = us_states[us_states.NAME !="Alaska"]
us_states = us_states[us_states.NAME !="Puerto Rico"]
us_states = us_states[us_states.NAME !="Hawaii"]
fig, ax = plt.subplots(1, 1, figsize=(12, 8))
us_states.boundary.plot(ax=ax, linewidth=1, color='black')
gdp_df = pd.DataFrame(
    {'State': ['California', 'Texas', 'New York', 'Florida', 'Illinois'],
    'GDP': [3000, 1800, 1700, 1200, 900]}
)
us_states = us_states.merge(gdp_df, left_on='NAME', right_on='State', how='left')
us_states.plot(column='GDP', ax=ax, legend=True, cmap='OrRd', missing_kwds={'color': 'lightgrey'})
for i in us_states.index:
    x=us_states.iloc[i]
    ax.annotate(x.STUSPS,xy=x.geometry.centroid.coords[0], fontsize=5,ha='center', color = "black", weight='semibold')
plt.show()

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd

# Load a shapefile of US states
us_states = gpd.read_file('https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_state_20m.zip')
#us_states=gpd.read_file("us_map2.csv")
us_states = us_states[us_states.NAME !="Alaska"]
us_states = us_states[us_states.NAME !="Puerto Rico"]
us_states = us_states[us_states.NAME !="Hawaii"]
fig, ax = plt.subplots(1, 1, figsize=(12, 8))
us_states.boundary.plot(ax=ax, linewidth=1, color='black')
gdp_df = pd.DataFrame(
    {'State': ['California', 'Texas', 'New York', 'Florida', 'Illinois'],
    'GDP': [3000, 1800, 1700, 1200, 900]}
)
us_states = us_states.merge(gdp_df, left_on='NAME', right_on='State', how='left')
us_states.plot(column='GDP', ax=ax, legend=True, cmap='OrRd', missing_kwds={'color': 'lightgrey'})
for i in us_states.index:
    if i!=28:
        x=us_states.iloc[i]
        ax.annotate(x.STUSPS,xy=x.geometry.centroid.coords[0], fontsize=5,ha='center', color = "black", weight='semibold')
import numpy as np
xyt=np.array(us_states.iloc[28]["geometry"].centroid.coords[0])
xyt[1]=xyt[1]+0.3
ax.annotate(
    "Massachusetts",
    xy=xyt,  # Coordinates of the point to annotate
#    xytext=(3, 7),  # Coordinates of the text
    xytext=(-70, 37),
    #bbox=dict( facecolor='none'),  # Box properties
    arrowprops=dict(arrowstyle="->"),  # Arrow properties
)
ax.annotate(
    "Texas",
    xy=(-100,32),  # Coordinates of the point to annotate
#    xytext=(3, 7),  # Coordinates of the text
    xytext=(-115, 27),
    #bbox=dict( facecolor='none'),  # Box properties
    arrowprops=dict(arrowstyle="->"),  # Arrow properties
)
plt.show()


















