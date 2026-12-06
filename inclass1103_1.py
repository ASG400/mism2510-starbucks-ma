StudentID= ["XPL"] * 100
#StudentID= [None] * 100
n=0
for c in range(100):
    StudentID[n]="Student"+str(n)
    n=n+1
print("My StudentID List:\n",StudentID)
for i in range(100):
    print("My studentID:",StudentID[i])