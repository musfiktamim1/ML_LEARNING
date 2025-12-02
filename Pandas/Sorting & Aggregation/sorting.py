import pandas as pd

data = {
    "Name":["Musfik","Tamim","Rahman"],
    "Age":[30,20,40],
    "Salary":[30000,20000,40000],
}

df = pd.DataFrame(data)
print(df)
df.sort_values(by=["Age","Salary"],ascending=[True,False],inplace=True)
print(df)