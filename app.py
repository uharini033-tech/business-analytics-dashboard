import streamlit as st
import pandas as pd

st.title("Business Analytics Dashboard")

# File uploader
uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

# If user uploads, use that file; else use default sales.csv
if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
else:
    data = pd.read_csv("sales.csv")

# Show data
st.subheader("Sales Data")
st.write(data)

# Total sales
st.subheader("Total Sales")
st.write(data["Sales"].sum())

# Sales by product
sales_by_product = data.groupby("Product")["Sales"].sum()
st.subheader("Sales By Product")
st.bar_chart(sales_by_product)

# Top selling product
top_product = sales_by_product.idxmax()
st.subheader("Top Selling Product")
st.success(f"Top Selling Product: {top_product}")

# Metric
st.metric("Total Sales", data["Sales"].sum())
