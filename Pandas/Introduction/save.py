import pandas as pd

data = {
    "Name":["musfik","rahman","tamim"],
    "Age":[17,18,19],
    "City":["Feni","CTG","DHAKA"]
}
df = pd.DataFrame(data)
df.to_csv("Pandas/Introduction/output.csv",index=False)
df.to_json("Pandas/Introduction/outputjson.json",index=False)
print(df)