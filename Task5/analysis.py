import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
df = pd.read_csv("sales.csv")

# View first 5 rows and dataset shape
print("First 5 rows:")
print(df.head())
print("\nDataset shape (rows, columns):", df.shape)

# Total sales
total_sales = df["Sales"].sum()
print("\nTotal Sales:", total_sales)

# Total sales by Category
category_sales = df.groupby("Category")["Sales"].sum()
print("\nTotal Sales by Category:")
print(category_sales)

# Total sales by Product
product_sales = df.groupby("Product")["Sales"].sum()
print("\nTotal Sales by Product:")
print(product_sales)

# Bar chart: Sales by Category
plt.figure(figsize=(7, 5))
category_sales.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()

# Bar chart: Sales by Product
plt.figure(figsize=(9, 5))
product_sales.plot(kind="bar", color="lightgreen", edgecolor="black")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("product_sales.png")
plt.close()

print("\nCharts saved as category_sales.png and product_sales.png")
