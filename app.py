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

from utils.charts import (
    sales_trend,
    sales_by_region,
    sales_by_category,
    top_products
)

from utils.reports import (
    convert_to_csv,
    convert_to_excel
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
# Load Data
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
# Sidebar Filters
# ---------------------------------

st.sidebar.header("🔍 Filters")

regions = ["All"] + sorted(
    sales_df["Region"].unique().tolist()
)

categories = ["All"] + sorted(
    sales_df["Category"].unique().tolist()
)

products = ["All"] + sorted(
    sales_df["Product"].unique().tolist()
)

selected_region = st.sidebar.selectbox(
    "Select Region",
    regions
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

selected_product = st.sidebar.selectbox(
    "Select Product",
    products
)

filtered_df = sales_df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if selected_product != "All":
    filtered_df = filtered_df[
        filtered_df["Product"] == selected_product
    ]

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

st.info(
    f"📍 Region: {selected_region} | "
    f"🛍 Category: {selected_category} | "
    f"📦 Product: {selected_product}"
)
# ---------------------------------
# KPI Dashboard
# ---------------------------------

st.subheader("📈 Business KPI Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Total Sales",
        f"₹ {total_sales(filtered_df):,.2f}"
    )

with col2:
    st.metric(
        "📦 Total Orders",
        total_orders(filtered_df)
    )

with col3:
    st.metric(
        "📦 Products",
        filtered_df["Product"].nunique()
    )

col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "📈 Total Profit",
        f"₹ {total_profit(filtered_df):,.2f}"
    )

with col5:
    st.metric(
        "💵 Average Order Value",
        f"₹ {average_order_value(filtered_df):,.2f}"
    )

with col6:
    st.metric(
        "🎯 Profit Margin",
        f"{profit_margin(filtered_df):.2f}%"
    )

# ---------------------------------
# Database Summary
# ---------------------------------

st.subheader("📊 Database Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Records",
        len(filtered_df)
    )

with col2:
    st.metric(
        "Categories",
        filtered_df["Category"].nunique()
    )

with col3:
    st.metric(
        "Regions",
        filtered_df["Region"].nunique()
    )

# ---------------------------------
# Sales Dataset
# ---------------------------------

st.subheader("📋 Sales Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ---------------------------------
# Sales Analytics Charts
# ---------------------------------

st.subheader("📈 Sales Analytics")

# Sales Trend
st.plotly_chart(
    sales_trend(filtered_df),
    use_container_width=True
)

# Region & Category Charts
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        sales_by_region(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        sales_by_category(filtered_df),
        use_container_width=True
    )

# Top Products Chart
st.plotly_chart(
    top_products(filtered_df),
    use_container_width=True
)
# ---------------------------------
# Data Types
# ---------------------------------

st.subheader("📌 Data Types")

st.dataframe(
    pd.DataFrame({
        "Column": filtered_df.columns,
        "Data Type": filtered_df.dtypes.astype(str).values
    }),
    use_container_width=True
)

# ---------------------------------
# Export Reports
# ---------------------------------

st.subheader("📤 Export Reports")

col1, col2 = st.columns(2)

with col1:

    csv = convert_to_csv(filtered_df)

    st.download_button(
        label="📄 Download CSV",
        data=csv,
        file_name="sales_report.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:

    excel = convert_to_excel(filtered_df)

    st.download_button(
        label="📊 Download Excel",
        data=excel,
        file_name="sales_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )

# ---------------------------------
# Footer
# ---------------------------------

st.markdown("---")

st.markdown(
    """
    **Sales Analytics Dashboard**

    Built using **Python, Streamlit, SQLite, Pandas, and Plotly**.
    """
)