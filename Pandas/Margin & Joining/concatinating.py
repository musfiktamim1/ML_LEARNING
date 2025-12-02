import pandas as pd

data1 = {
    "ID":[1,2],
    "Name":["Musfik","Rahman"]
}
data2 = {
    "ID":[3,4],
    "Name":["Tamim","Jarry"]
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

df_concate = pd.concat([df1,df2],ignore_index=True)
df_concate2 = pd.concat([df1,df2],ignore_index=True,axis=1)

print(df_concate)
print(df_concate2)