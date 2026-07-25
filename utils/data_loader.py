import pandas as pd

def load_sales_data():

    df = pd.read_csv("data/sales.csv")

    df["Order_Date"] = pd.to_datetime(df["Order_Date"])

    numeric_columns = [
        "Quantity",
        "Unit_Price",
        "Discount",
        "Sales",
        "Profit"
    ]

    df[numeric_columns] = df[numeric_columns].apply(
        pd.to_numeric,
        errors="coerce"
    )

    return df