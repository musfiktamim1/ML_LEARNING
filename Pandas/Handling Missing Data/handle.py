import pandas as pd
data = {
    "Name" :["Musfik",None,"Tamim","Jarry","Tom","Mikey","Draken"],
    "Age":[10,None,30,40,50,60,70],
    "Salary":[10000,None,30000,40000,50000,60000,70000],
    "Performance Score":[85,None,70,60,50,40,10]
}

df = pd.DataFrame(data)
df.dropna(inplace=True,axis=0)
print(df)
# df.dropna(inplace=True,axis=1)
# print(df)