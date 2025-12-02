import pandas as pd

data = {
    "ID":[1,2,3,4,5,6],
    "VALUE":[10,20,None,30,None,50]
}

df = pd.DataFrame(data)
print(df)
print(df.isnull())
print(df.isnull().sum())

df["VALUE"].interpolate(method="linear",inplace=True)

print(df)