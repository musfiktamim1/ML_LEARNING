import pandas as pd

df_csv = pd.read_csv("Pandas/Elements/sales_data_sample.csv",encoding="latin1")
df_json = pd.read_json("Pandas/Elements/sample_Data.json")
# df_excel = pd.read_excel("Pandas/SampleSuperstore.xlsx")
print(df_csv)
print(df_json)
# print(df_excel)
