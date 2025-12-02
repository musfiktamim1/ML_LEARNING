import pandas as pd

data = {
    "Name":["Musfik","Tamim","Rahman"],
    "Age":[30,20,40],
    "Salary":[30000,20000,40000],
}

df = pd.DataFrame(data)
print(df)

print(df["Age"].sum())
print(df["Salary"].sum())
print(df["Salary"].mean())
print(df["Age"].mean())
print(df["Age"].min())
print(df["Salary"].min())