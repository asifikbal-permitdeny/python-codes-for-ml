import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

dataset=pd.read_excel('House_Price.xlsx',header=0)
#print(dataset.describe())

print("clearing the outliers of n_hot_rooms capping and flooring method")

o_l=np.percentile(dataset.n_hot_rooms,[99])
print(o_l)

upperlimit=np.percentile(dataset.n_hot_rooms,[99])[0] 

print("printing the value which is larger than the upper limit of the values")

print(dataset[dataset.n_hot_rooms>upperlimit])