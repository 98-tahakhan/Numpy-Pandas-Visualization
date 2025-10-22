import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load Data
df = pd.read_csv('2009.csv')

# Step 2: Total Sales by Region
region_sales = df.groupby('Outlet_Location_Type')['Item_Outlet_Sales'].sum().reset_index()
print("Total Sales by Region: \n", region_sales)

# Step 3: Best Selling Products
best_product = (
    df.groupby('Item_Type')['Item_Outlet_Sales']
    .sum()
    .reset_index()
    .sort_values(by='Item_Outlet_Sales', ascending=False)
)
print("The Best Selling Product: \n", best_product.head(1))

# Step 4: Average Order Value
avg_order_value = df['Item_Outlet_Sales'].mean()
print("The Average Order Value:\n", avg_order_value)

# Step 5: Visualization
plt.figure(figsize=(10, 6))
plt.bar(best_product['Item_Type'], best_product['Item_Outlet_Sales'], color='skyblue')
plt.title('Total Sales by Item Type')
plt.xlabel('Item Type')
plt.ylabel('Total Sales')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
