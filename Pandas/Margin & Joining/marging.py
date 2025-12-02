import pandas as pd

data1 = {
    "ID":[1,2,3,4,5],
    "Name":["Musfik","Rahman","Tamim","TOM","JARRY"]
}

data2 = {
    "ID":[1,2,3,4,1],
    "OrderAmount":[250,300,200,350,400]
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

df_marged = pd.merge(df1,df2,on="ID",how="outer")

print(df_marged)