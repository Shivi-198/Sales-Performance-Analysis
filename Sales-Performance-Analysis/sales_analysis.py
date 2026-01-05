import pandas as pd
import matplotlib.pyplot as plt
import openpyxl 

df = pd.read_excel("data/Product-Sales-Region.xlsx")

print(df.head())
# df.info()
#print(df.describe())

# Total Sales
total_sales=df['TotalPrice'].sum()
print("Total Sales: ",total_sales)

# Sales by Product
top_products=df.groupby('Product')['TotalPrice'].sum().sort_values(ascending=False).head(5)
print("Top 5 Products by Sales: ",top_products)

# CHART 1: Top 5 Products by Sales (Bar Chart)
plt.figure()
top_products.plot(kind='bar')
plt.title("Top 5 Products by Sales")
plt.xlabel("Product")
plt.ylabel("TotalPrice")
plt.tight_layout()
plt.savefig("charts/top_products.png")
plt.show()

# Monthly Sales
df['Month'] = df['OrderDate'].dt.month
monthly_sales=df.groupby('Month')['TotalPrice'].sum()

# CHART 2: Monthly Sales Trend (Line Chart)
plt.figure()
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("TotalPrice")
plt.xticks(monthly_sales.index)
plt.tight_layout()
plt.savefig("charts/Monthly_Sales.png")
plt.show()

# Sales by Region
region_sales = df.groupby('Region')['TotalPrice'].sum().sort_values(ascending=False)



