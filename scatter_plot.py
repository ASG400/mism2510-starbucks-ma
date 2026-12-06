import pandas as pd
import matplotlib.pyplot as plt

fat=pd.read_csv("bodyfat.csv")
plt.figure(figsize=(17,10))
plt.scatter(fat['Neck'], fat['Chest'], c=fat['Age'],s=fat['BodyFat']**2 , alpha=0.7,cmap = 'gnuplot2')
plt.title('BodyFat',fontsize=25)
plt.xlabel('Neck', fontsize=20)
plt.ylabel('Chest', fontsize=20)
plt.grid(True)
cb= plt.colorbar()
cb.set_label('Age', fontsize=20)
plt.show()

f = plt.figure(figsize=(19, 15))
plt.matshow(fat.corr(), fignum=f.number,cmap ='viridis')
plt.xticks(range(18),fat.columns, rotation=45) 
plt.yticks(range(18),fat.columns) 
cb = plt.colorbar()
cb.ax.tick_params(labelsize=14)
plt.title('Correlation Matrix', fontsize=16);