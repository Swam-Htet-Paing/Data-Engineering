import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("retail_sales_practice.csv")

# print("Task 1\n")
# print("First 10 rows: ", df.head(n=10))
# print("\nNumber of rows and columns: ", df.shape)
# print("\nColumn names: ", df.columns.tolist())
# missing = df.isnull().sum()
# print("\nMissing values", missing)
# print("\nDuplicate rows: ", df.duplicated().sum())


# print("Task 2\n")
# print("Statistics for units_sold column")
# print("Mean: ", df["units_sold"].mean())
# print("Median: ",df["units_sold"].median())
# print("Minimum: ",df["units_sold"].min())
# print("Maximum: ",df["units_sold"].max(), "\n")

# print("Statistics for unit_price column")
# print("Mean: ", df["unit_price"].mean())
# print("Median: ",df["unit_price"].median())
# print("Minimum: ",df["unit_price"].min())
# print("Maximum: ",df["unit_price"].max(), "\n")

# print("Statistics for revenue column")
# print("Mean: ", df["revenue"].mean())
# print("Median: ",df["revenue"].median())
# print("Minimum: ",df["revenue"].min())
# print("Maximum: ",df["revenue"].max(), "\n")

# print("Statistics for  customer_rating column")
# print("Mean: ", df["customer_rating"].mean())
# print("Median: ",df["customer_rating"].median())
# print("Minimum: ",df["customer_rating"].min())
# print("Maximum: ",df["customer_rating"].max(), "\n")

print("Total revenue: ", df["revenue"].sum())
revenue_by_category = df.groupby("product_category")["revenue"].sum()
top_category = revenue_by_category.idxmax()
print(f"Product category with highest total revenue: {top_category} ({revenue_by_category[top_category]:,.2f})")


print("Task 3\n")
plt.figure(figsize=(8,5))
sns.histplot(df["revenue"], bins=40, kde=True)
plt.title("Distribution of revenue")
plt.xlabel("Revenue")
plt.ylabel("Number of Transactions")
plt.show()