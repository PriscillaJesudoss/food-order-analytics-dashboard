import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Read Dataset
# -----------------------------
df = pd.read_csv("food_order_data.csv")

# -----------------------------
# Data Cleaning
# -----------------------------

# Remove duplicate records
df = df.drop_duplicates()

# Remove extra spaces
text_columns = ["Customer_Name", "Restaurant", "City"]

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

# Convert text to Proper Case
for col in text_columns:
    df[col] = df[col].str.title()

# Convert Order_Amount to numeric
df["Order_Amount"] = pd.to_numeric(df["Order_Amount"], errors="coerce")

# Convert Order_Date to Date
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

# Fill missing city
df["City"] = df["City"].replace("Nan", pd.NA)
df["City"] = df["City"].fillna("Unknown")

# Fill missing Order Amount with average
df["Order_Amount"] = df["Order_Amount"].fillna(df["Order_Amount"].mean())

# Remove invalid dates
df = df.dropna(subset=["Order_Date"])

print(df)

# =====================================================
# CHART 1 - Orders by Restaurant
# =====================================================

restaurant = df["Restaurant"].value_counts()

plt.figure(figsize=(8,5))
plt.bar(restaurant.index, restaurant.values)

plt.title("Orders by Restaurant")
plt.xlabel("Restaurant")
plt.ylabel("Number of Orders")

plt.xticks(rotation=45)

plt.show()

# =====================================================
# CHART 2 - Orders by City
# =====================================================

city = df["City"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    city.values,
    labels=city.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Orders by City")

plt.show()

# =====================================================
# CHART 3 - Average Order Amount by Restaurant
# =====================================================

avg_order = df.groupby("Restaurant")["Order_Amount"].mean()

plt.figure(figsize=(8,5))

plt.bar(avg_order.index, avg_order.values)

plt.title("Average Order Amount by Restaurant")
plt.xlabel("Restaurant")
plt.ylabel("Average Order Amount")

plt.xticks(rotation=45)

plt.show()

# =====================================================
# CHART 4 - Order Amount vs Order Date
# =====================================================

plt.figure(figsize=(8,5))

plt.scatter(df["Order_Date"], df["Order_Amount"])

plt.title("Order Amount vs Order Date")
plt.xlabel("Order Date")
plt.ylabel("Order Amount")

plt.xticks(rotation=45)

plt.show()