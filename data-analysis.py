import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load Data
df = pd.read_csv('2009.csv')

df['Item_Visibility'] = df['Item_Visibility'].replace(0, np.nan)
df['Item_Visibility'] = df['Item_Visibility'].fillna(df['Item_Visibility'].mean())
# print(df.iloc[:,:5].describe())
df['Total'] = df['Item_MRP'] * df['Item_Outlet_Sales']
print(df['Total'].head())
print(df['Total'].describe())