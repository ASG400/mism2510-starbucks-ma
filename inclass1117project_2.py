import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib import colormaps
list(colormaps)

mass_states = gpd.read_file('partnership_shapefiles_25v2_24.zip',layer="PVS_25_v2_county_24")
#mass_states = gpd.read_file('pvs_batch_form_24.zip',layer="PVS_25_v2_county_24")

fig, ax = plt.subplots(1, 1, figsize=(12, 8))
mass_states.boundary.plot(ax=ax, linewidth=1, color='black')

#https://www.census.gov/geographies/mapping-files/time-series/geo/partnership.html