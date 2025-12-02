#describe

import pandas as pd
import numpy as np

data = {
    "Name" :["Musfik","Rahman","Tamim","Jarry","Tom","Mikey","Draken"],
    "Age":[10,20,30,40,50,60,70],
    "Salary":[10000,20000,30000,40000,50000,60,70000],
    "Performance Score":[85,90,70,60,50,40,10]
}

df = pd.DataFrame(data)
describe = df.describe()
print(df)
print("describe data")
print(describe)
