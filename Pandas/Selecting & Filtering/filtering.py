import pandas as pd

df = pd.read_csv("Pandas/Elements/sales_data_sample.csv",encoding="latin1")

filtered_data = df[df["SALES"]>4000]
print(filtered_data)
filtered_data = df[(df["SALES"]>4000) & (df["SALES"]>4500)]
print(filtered_data)