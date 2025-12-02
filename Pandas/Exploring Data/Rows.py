#head() / tail()
#(n) -> n rows data -> default 5 rows 

import pandas as pd

df = pd.read_csv("Pandas/Elements/sales_data_sample.csv",encoding="latin1")

head_datas = df.head(10) #top 10 rows
tail_datas = df.tail(10) #bottom 10 rows

print(head_datas)
print(tail_datas)