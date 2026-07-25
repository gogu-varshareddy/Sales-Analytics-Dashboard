import pandas as pd
from io import BytesIO


def convert_to_csv(df):
    """
    Convert DataFrame to CSV format.
    """
    return df.to_csv(index=False).encode("utf-8")


def convert_to_excel(df):
    """
    Convert DataFrame to Excel format.
    """
    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            sheet_name="Sales Report",
            index=False
        )

    return output.getvalue()