import pandas as pd

data = {
    "Name" :["Musfik","Rahman","Tamim","Jarry","Tom","Mikey","Draken"],
    "Age":[10,20,30,40,50,60,70],
    "Salary":[10000,20000,30000,40000,50000,60000,70000],
    "Performance Score":[85,90,70,60,50,40,10]
}

df = pd.DataFrame(data)
df["BONUS"] = (df["Salary"] * 0.1)
df["Total Salary"] = df["BONUS"] + df["Salary"]
df.insert(0,"EMPLOYEE ID",[10,20,30,40,50,60,70])
print(df)