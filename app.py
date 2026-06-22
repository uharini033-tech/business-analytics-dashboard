import streamlit as st
import pandas as pd

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

st.title("Business Analytics Dashboard")

st.subheader("Sales Data")
st.write(data)

st.subheader("Total Sales")
st.write(data["Sales"].sum())

st.subheader("Sales By Product")
sales_by_product = data.groupby("Product")["Sales"].sum()

st.bar_chart(sales_by_product)
st.subheader("Top Selling Product")

top_product = sales_by_product.idxmax()

st.success(f"Top Selling Product: {top_product}")
st.metric("Total Sales", data["Sales"].sum())