import sqlite3
import pandas as pd
import os

DATABASE = "database/sales.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def create_sales_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (

            Order_ID TEXT PRIMARY KEY,
            Order_Date TEXT,
            Customer_Name TEXT,
            Region TEXT,
            Category TEXT,
            Product TEXT,
            Quantity INTEGER,
            Unit_Price REAL,
            Discount REAL,
            Sales REAL,
            Profit REAL

        )
    """)

    conn.commit()
    conn.close()


def import_csv_to_database():

    conn = get_connection()

    df = pd.read_csv("data/sales.csv")

    # Remove old table if it exists
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS sales")
    conn.commit()

    # Import CSV
    df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()


def get_sales_data():

    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM sales",
        conn
    )

    conn.close()

    return df