#info()
"""
columns,rows
what type of column
missing data
"""

import pandas as pd

df = pd.read_csv("Pandas/Elements/sales_data_sample.csv",encoding="latin1")

info = df.info()

print(info)
