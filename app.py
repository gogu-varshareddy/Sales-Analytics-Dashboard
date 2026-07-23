import streamlit as st

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ----------------------------
# Title
# ----------------------------
st.title("📊 Sales Analytics Dashboard")

st.write("""
Welcome to the Sales Analytics Dashboard.

This application helps you:

✅ Analyze Sales Performance

✅ Monitor Business KPIs

✅ Visualize Sales Trends

✅ Filter Data by Region and Category

✅ Export Reports
""")