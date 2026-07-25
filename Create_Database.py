import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("Food_Order_Data_Cleaned.csv")

# Create database connection
conn = sqlite3.connect("SQL/food_orders.db")

# Create SQL table
df.to_sql(
    "orders",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Database Created Successfully")