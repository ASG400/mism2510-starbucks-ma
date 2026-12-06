import pandas as pd
import numpy as np
apple=pd.DataFrame({"c1":[1,2],"c2":[3,4]}) 
orange=pd.DataFrame({"b1":[100,200,300],
                     "b2":[1000,2000,3000]
                     }) 
#print the value 200
print(orange.iloc[1,0])
#change the value 200 to 20000
orange.iloc[1,0]=20000
#change the value 3000 to half of it
orange.iloc[2,1]=orange.iloc[2,1]/2
#add all values in the second column in orange table
c2sum=orange.iloc[0,1]+orange.iloc[1,1]+orange.iloc[2,1]
#for loop
c2sum_my=0
for i in range(3):
    c2sum_my=c2sum_my+orange.iloc[i,1]
#line 16 to 18 is equivalent to
c2sum_my=0 #0
c2sum_my=c2sum_my+orange.iloc[0,1]
c2sum_my=c2sum_my+orange.iloc[1,1]
c2sum_my=c2sum_my+orange.iloc[2,1]

#class activity
 
(1000-150)**2+(2000-150)**2+(1500-150)**2

squared_sum=0
squared_sum=squared_sum+(orange.iloc[0,1]-150)**2
squared_sum=squared_sum+(orange.iloc[1,1]-150)**2
squared_sum=squared_sum+(orange.iloc[2,1]-150)**2 

#Another way 
squared_sum=0

for i in range(3):
    c2sum_my=c2sum_my+orange.iloc[i,1]**2 