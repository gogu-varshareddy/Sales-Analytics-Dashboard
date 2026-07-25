def total_sales(df):
    return df["Sales"].sum()


def total_orders(df):
    return len(df)


def total_customers(df):
    # Dataset doesn't contain Customer_Name
    return 0


def total_profit(df):
    return df["Profit"].sum()


def average_order_value(df):
    if len(df) == 0:
        return 0
    return df["Sales"].mean()


def profit_margin(df):
    sales = df["Sales"].sum()

    if sales == 0:
        return 0

    return (df["Profit"].sum() / sales) * 100