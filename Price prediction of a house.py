print("lets get to work")

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

dataset=pd.read_excel('House_Price.xlsx',header=0)

print("printing the head")
print(dataset.head())

print("the shape of the dataset is ", dataset.shape)

print("lets see the EDD of the dataset we are working on")

print(dataset.describe())

print(sns.jointplot(x='n_hot_rooms', y='price',data=dataset))
plt.show()
print(sns.jointplot(x='rainfall', y='price',data=dataset))
plt.show()

sns.countplot(x="airport",data=dataset)
plt.show()

sns.countplot(x="waterbody",data=dataset)
plt.show()

