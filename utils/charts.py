import plotly.express as px


def sales_trend(df):
    daily_sales = (
        df.groupby("Order_Date")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        daily_sales,
        x="Order_Date",
        y="Sales",
        title="Sales Trend"
    )

    return fig


def sales_by_region(df):
    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        region_sales,
        x="Region",
        y="Sales",
        title="Sales by Region"
    )

    return fig


def sales_by_category(df):
    category_sales = (
        df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        category_sales,
        names="Category",
        values="Sales",
        title="Sales by Category"
    )

    return fig


def top_products(df):
    products = (
        df.groupby("Product")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        products,
        x="Sales",
        y="Product",
        orientation="h",
        title="Top 10 Products"
    )

    return fig