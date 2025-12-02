"""
1. how big your data
2. whate are the names of columns

shape & columns

"""

import pandas as pd

df = pd.read_csv("Pandas/Elements/sales_data_sample.csv",encoding="latin1")

shape = df.shape
columns = df.columns

print(shape)
print(columns)