import pandas as pd
import matplotlib.pyplot as plt

# 1. Create sample sales data
data = {
    "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile",
                "Tablet", "Laptop", "Mobile"],
    "Category": ["Electronics", "Electronics", "Electronics",
                 "Electronics", "Electronics", "Electronics",
                 "Electronics", "Electronics"],
    "Sales": [50000, 20000, 55000, 15000, 25000, 18000, 60000, 22000],
    "Quantity": [2, 3, 2, 1, 4, 2, 3, 2]
}

# 2. Create DataFrame
df = pd.DataFrame(data)

# 3. Save data to CSV
df.to_csv("sales_data.csv", index=False)

# 4. Load CSV file using Pandas
df = pd.read_csv("sales_data.csv")

print("Sales Data:")
print(df)

# 5. Display first five rows
print("\nFirst Five Rows:")
print(df.head())

# 6. Display DataFrame information
print("\nDataFrame Shape:")
print(df.shape)

print("\nData Summary:")
print(df.describe())

# 7. Calculate total sales
print("\nTotal Sales:")
print(df["Sales"].sum())

# 8. Group sales by product
print("\nSales by Product:")
product_sales = df.groupby("Product")["Sales"].sum()
print(product_sales)

# 9. Filter rows
print("\nSales Above 30000:")
print(df.loc[df["Sales"] > 30000])

# 10. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 11. Create Bar Chart
product_sales.plot(kind="bar", color="skyblue")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.savefig("sales_chart.png")
plt.show()

print("\nData Analysis Completed Successfully!")