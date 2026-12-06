import pandas as pd
import numpy as np

data=pd.read_csv('weather_orginal.csv')
print(data)
sLength = len(data['play'])


for x in range(sLength):
    print(type(data.iloc[x,0]))
for x in range(sLength):
    print(pd.isnull(data.iloc[x,0]))
  
## find max freq and index    

Freq=pd.DataFrame({'sunny': [0], 'overcast':0, 'rainy':0})   
for x in range(sLength):
    if not pd.isnull(data.iloc[x,0]):
        if data.iloc[x,0]=="sunny":
            Freq.iloc[0,0] =Freq.iloc[0,0]+1
        if data.iloc[x,0]=="overcast":
            Freq.iloc[0,1] =Freq.iloc[0,1]+1
        if data.iloc[x,0]=="rainy":
            Freq.iloc[0,2] =Freq.iloc[0,2]+1
maxfreq=0
maxindex=0
for x in range(3):
    if Freq.iloc[0,x]>maxfreq:
        maxfreq=Freq.iloc[0,x]
        maxindex=x
Imputed_value= Freq.columns[maxindex]       
####################imputation

for x in range(sLength):
    if pd.isnull(data.iloc[x,0]):
        data.iloc[x,0]=Imputed_value 
##unmerical        
sum=0
count=0
idx=1
for x in range(sLength):
    if not pd.isnull(data.iloc[x,idx]):
        sum=sum+ data.iloc[x,idx]
        count=count+1
average=sum/count
##imputation
for x in range(sLength):
    if pd.isnull(data.iloc[x,idx]):
        data.iloc[x,idx]=average 
pd.set_option('display.max_columns', None)
#pd.set_option("max_rows", None)
#pd.set_option("max_rows", 10)
print(data)
 
##categorical to numerical

data['to_num0']=np.repeat(0,sLength)
data['to_num1']=np.repeat(0,sLength)
data['to_num2']=np.repeat(0,sLength)

print(data)


for x in range(sLength):
    if data.iloc[x,0]=="sunny":
        data.iloc[x,5] =1
        data.iloc[x,6] =0
        data.iloc[x,7] =0
    if data.iloc[x,0]=="overcast":
        data.iloc[x,5] =0
        data.iloc[x,6] =1
        data.iloc[x,7] =0
    if data.iloc[x,0]=="rainy":
        data.iloc[x,5] =0
        data.iloc[x,6] =0
        data.iloc[x,7] =1
print(data)
##to add a column =temperature*humidity

data['multiple_two_clumn']=np.repeat(0,sLength)
print(data)
for x in range(sLength):
    data.iloc[x,8]=int(data.iloc[x,1]*data.iloc[x,2])

print(data)



##To normalize "humidity"
# we first find maximum and minimum

##maximum
max_humidity=0
for x in range(sLength):
    if data.iloc[x,2]>max_humidity:
        max_humidity=data.iloc[x,2]
print(max_humidity)

##minimum
min_humidity=10000000
for x in range(sLength):
    if data.iloc[x,2]<min_humidity:
        min_humidity=data.iloc[x,2]
print(min_humidity)
#create Humidity Normalization
data['Humidity_Normalized']=np.repeat(0.0,sLength)
for x in range(sLength):
    data.iloc[x,9]=(data.iloc[x,2]-min_humidity)/(max_humidity-min_humidity)
print(data)

data=data.drop(columns=["to_num0"])
print(data)

data.to_csv("weather_result.csv",index=False)
#Out=pd.DataFrame(X_train) copy data
#df.drop([0, 1]) drop rows
#print(dir(data["play"]))



        




         