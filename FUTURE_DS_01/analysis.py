import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("sales_data.csv")

# ------------------ NUMERICAL OUTPUT ------------------
print("Total Revenue:", data["Sales"].sum())
print("Total Quantity Sold:", data["Quantity"].sum())
print("Total Profit:", data["Profit"].sum())

print("Best Selling Product:", data.groupby("Product")["Sales"].sum().idxmax())
print("Top Category:", data.groupby("Category")["Sales"].sum().idxmax())
print("Best Region:", data.groupby("Region")["Sales"].sum().idxmax())


# ------------------ CHART 1: Sales by Region ------------------
plt.figure()
region_sales = data.groupby("Region")["Sales"].sum()
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()


# ------------------ CHART 2: Monthly Sales Trend ------------------
plt.figure()
data["Order Date"] = pd.to_datetime(data["Order Date"])
monthly_sales = data.groupby(data["Order Date"].dt.to_period("M"))["Sales"].sum()
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()


# ------------------ CHART 3: Top Products ------------------
plt.figure()
top_products = data.groupby("Product")["Sales"].sum().sort_values(ascending=False)
top_products.plot(kind="bar")
plt.title("Top Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()


# ------------------ CHART 4: Category Performance ------------------
plt.figure()
category_sales = data.groupby("Category")["Sales"].sum()
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()
