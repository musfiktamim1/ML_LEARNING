import pandas as pd

data = {
    "Name":["musfik","tamim","rahman","jarry","tom","hello"],
    "Age":[20,20,30,40,35,30],
    "Salary":[50000,40000,60000,50000,40000,60000],
}

df = pd.DataFrame(data)
print(df)

grouped = df.groupby(by="Age")["Salary"].sum()
print(grouped)