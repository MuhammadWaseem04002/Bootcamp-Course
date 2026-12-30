import numpy as np
import pandas as pd
# marks=np.array([78,35,92,64,50])

# print(marks+5)

# print(marks.mean())

# passed = marks>=40

# print(marks[passed])

# print(passed.sum())




df = pd.read_csv("orders.csv")
ok = df[df["status"] !="cancelled"]
df2=ok.groupby("city")["amount"].sum()
print(df2)