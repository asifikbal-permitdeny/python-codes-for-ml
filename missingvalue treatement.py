import pandas as pd
data=pd.read_excel('House_Price.xlsx')
print(data.info())

data.n_hos_beds =data.n_hos_beds.fillna(data.n_hos_beds.mean())

print(data.info())

data.waterbody= data.waterbody.fillna("Lake and River")
print(data.info())


