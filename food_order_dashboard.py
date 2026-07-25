import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Food Order Analytics Dashboard",
    page_icon="🍔",
    layout="wide"
)

st.title("🍔 Food Order Analytics Dashboard")

# --------------------------------------------------
# Connect to SQL Database
# --------------------------------------------------

conn = sqlite3.connect("SQL/food_orders.db")

# Load Data
df = pd.read_sql("SELECT * FROM orders", conn)

# --------------------------------------------------
# KPI Metrics
# --------------------------------------------------

total_orders = len(df)
total_revenue = df["Order_Amount"].sum()
avg_order_value = df["Order_Amount"].mean()
unique_restaurants = df["Restaurant"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Orders", total_orders)

with col2:
    st.metric("Total Revenue", f"${total_revenue:,.0f}")

with col3:
    st.metric("Average Order Value", f"${avg_order_value:,.0f}")

with col4:
    st.metric("Restaurants", unique_restaurants)

# --------------------------------------------------
# Revenue by Restaurant
# --------------------------------------------------

restaurant_revenue = pd.read_sql("""
SELECT Restaurant,
       SUM(Order_Amount) AS Revenue
FROM orders
GROUP BY Restaurant
ORDER BY Revenue DESC
""", conn)

st.subheader("Revenue by Restaurant")

fig_bar = px.bar(
    restaurant_revenue,
    x="Restaurant",
    y="Revenue",
    title="Revenue by Restaurant"
)

st.plotly_chart(fig_bar, use_container_width=True)

# --------------------------------------------------
# Orders by City
# --------------------------------------------------

city_orders = pd.read_sql("""
SELECT City,
       COUNT(*) AS Orders
FROM orders
GROUP BY City
ORDER BY Orders DESC
""", conn)

st.subheader("Orders by City")

fig_pie = px.pie(
    city_orders,
    names="City",
    values="Orders",
    title="Orders by City"
)

st.plotly_chart(fig_pie, use_container_width=True)

# --------------------------------------------------
# Order Amount Distribution
# --------------------------------------------------

st.subheader("Order Amount Distribution")

fig_scatter = px.scatter(
    df,
    x="Order_Date",
    y="Order_Amount",
    color="Restaurant",
    hover_data=["Customer_Name", "City"]
)

st.plotly_chart(fig_scatter, use_container_width=True)

# --------------------------------------------------
# Data Table
# --------------------------------------------------

st.subheader("Food Order Data")

st.dataframe(df)

# Close Connection
conn.close()