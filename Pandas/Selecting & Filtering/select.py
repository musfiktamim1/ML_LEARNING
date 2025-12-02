import pandas as pd


df = pd.read_csv("Pandas/Elements/sales_data_sample.csv",encoding="latin1")
column = df["SALES"]
columns = df[["PRODUCTCODE","SALES"]]

print(column)
print(columns)