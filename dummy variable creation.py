print("lets work with dummy variable")
import pandas as pd

data=pd.read_excel("House_price.xlsx")

print(data.head())

data=pd.get_dummies(data,dtype=int)
print(data.head())
