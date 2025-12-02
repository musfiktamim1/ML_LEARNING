import pandas as pd

data = {
    "ID":[1,2,3,4,5,6],
    "VALUE":[10,20,None,30,None,50],
    "NAME":["MUSFIK",None,"TAMIM","RAHMAN",None,None]
}

df = pd.DataFrame(data)
print(df)
print(df.isnull())
print(df.isnull().sum())

df["NAME"].interpolate(method="polynomial",inplace=True)

print(df)