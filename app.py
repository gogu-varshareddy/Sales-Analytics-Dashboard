import streamlit as st
import pandas as pd

from database.database import (
    create_sales_table,
    import_csv_to_database,
    get_sales_data
)

from utils.metrics import (
    total_sales,
    total_orders,
    total_profit,
    average_order_value,
    profit_margin
)

# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------
# Database Setup
# ---------------------------------

create_sales_table()
import_csv_to_database()

# ---------------------------------
# Load Data from SQLite
# ---------------------------------

sales_df = get_sales_data()

# ---------------------------------
# Data Cleaning
# ---------------------------------

sales_df = sales_df.drop_duplicates()

sales_df["Order_Date"] = pd.to_datetime(
    sales_df["Order_Date"],
    errors="coerce"
)

numeric_columns = [
    "Quantity",
    "Unit_Price",
    "Discount",
    "Sales",
    "Profit"
]

for column in numeric_columns:
    sales_df[column] = pd.to_numeric(
        sales_df[column],
        errors="coerce"
    )

sales_df = sales_df.fillna(0)

# ---------------------------------
# Title
# ---------------------------------

st.title("📊 Sales Analytics Dashboard")

st.write("""
Welcome to the Sales Analytics Dashboard.

✅ Analyze Sales Performance

✅ Monitor Business KPIs

✅ Visualize Sales Trends

✅ Filter Data by Region and Category

✅ Export Reports
""")

# ---------------------------------
# KPI Dashboard
# ---------------------------------

st.subheader("📈 Business KPI Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Total Sales",
        f"₹ {total_sales(sales_df):,.2f}"
    )

with col2:
    st.metric(
        "📦 Total Orders",
        total_orders(sales_df)
    )

with col3:
    st.metric(
        "📦 Products",
        sales_df["Product"].nunique()
    )

col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "📈 Total Profit",
        f"₹ {total_profit(sales_df):,.2f}"
    )

with col5:
    st.metric(
        "💵 Average Order Value",
        f"₹ {average_order_value(sales_df):,.2f}"
    )

with col6:
    st.metric(
        "🎯 Profit Margin",
        f"{profit_margin(sales_df):.2f}%"
    )

# ---------------------------------
# Database Summary
# ---------------------------------

st.subheader("📊 Database Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Records",
        len(sales_df)
    )

with col2:
    st.metric(
        "Categories",
        sales_df["Category"].nunique()
    )

with col3:
    st.metric(
        "Regions",
        sales_df["Region"].nunique()
    )

# ---------------------------------
# Sales Dataset
# ---------------------------------

st.subheader("📋 Sales Dataset")

st.dataframe(
    sales_df,
    use_container_width=True
)

# ---------------------------------
# Data Types
# ---------------------------------

st.subheader("📌 Data Types")

st.dataframe(
    pd.DataFrame({
        "Column": sales_df.columns,
        "Data Type": sales_df.dtypes.astype(str).values
    }),
    use_container_width=True
)