"""Clean the messy orders export (EdVyro Python Task 3)."""

import datetime
import sys
import re
import pandas as pd


STATUS = {
    "delivered": "Delivered",
    "shipped": "Shipped",
    "cancelled": "Cancelled",
    "canceled": "Cancelled",
    "returned": "Returned",
}


def parse_order_date(text):
    """Convert supported date formats into datetime.date."""
    text = str(text).strip()

    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%d %b %Y",
    ]

    for fmt in formats:
        try:
            return datetime.datetime.strptime(text, fmt).date()
        except ValueError:
            continue

    return None


def clean_city(text):
    """Standardise city names."""
    city = str(text).strip().lower()

    cities = {
        "mumbai": "Mumbai",
        "jaipur": "Jaipur",
        "lucknow": "Lucknow",
        "nagpur": "Nagpur",
        "indore": "Indore",
        "pune": "Pune",
    }

    return cities.get(city, city.title())


def clean_price(text):
    """Convert rupee-formatted prices into integers."""
    text = str(text).strip()
    text = text.replace("₹", "").replace(",", "")
    text = re.sub(r"(?i)rs\.?", "", text)
    text = text.replace(" ", "")

    try:
        return int(text)
    except ValueError:
        return None


def clean_quantity(value):
    """Convert quantity into integer. Keep blanks missing."""
    value = str(value).strip()

    if value == "":
        return None

    try:
        return int(value)
    except ValueError:
        return None


def normalise_status(text):
    """Standardise order status."""
    status = str(text).strip().lower()
    return STATUS.get(status, status.title())


def clean(df):
    """Clean the complete orders table and create a report."""

    df = df.copy()
    report = {"rows_before": len(df)}

    # Count problems before fixing them
    report["date_format_variants"] = sum(
        str(value).strip() != str(parse_order_date(value))
        for value in df["order_date"]
    )

    report["city_spelling_variants"] = sum(
        str(value) != clean_city(value)
        for value in df["city"]
    )

    report["price_format_variants"] = sum(
        str(value).strip() != str(clean_price(value))
        for value in df["unit_price_inr"]
    )

    report["blank_quantities"] = sum(
        str(value).strip() == ""
        for value in df["quantity"]
    )

    report["status_spelling_variants"] = sum(
        str(value) != normalise_status(value)
        for value in df["status"]
    )

    report["duplicates_removed"] = int(df.duplicated().sum())

    # Remove exact duplicate rows
    df = df.drop_duplicates().copy()

    # Apply cleaning functions
    df["order_date"] = df["order_date"].map(parse_order_date)
    df["city"] = df["city"].map(clean_city)
    df["unit_price_inr"] = df["unit_price_inr"].map(clean_price)
    df["quantity"] = df["quantity"].map(clean_quantity)
    df["status"] = df["status"].map(normalise_status)

    # Calculate revenue; missing quantity stays missing
    df["revenue_inr"] = (
        pd.to_numeric(df["quantity"], errors="coerce")
        * pd.to_numeric(df["unit_price_inr"], errors="coerce")
    )

    report["rows_after"] = len(df)

    return df, report


def revenue_by_city(df):
    """Calculate delivered revenue city-wise."""

    delivered = df[df["status"] == "Delivered"].copy()

    missing = int(delivered["quantity"].isna().sum())

    revenue = (
        delivered.dropna(subset=["quantity", "unit_price_inr"])
        .groupby("city")["revenue_inr"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\nDelivered orders with missing quantity:", missing)
    print("\nRevenue by city (Delivered orders only):")

    return revenue


def main(src, out):
    raw = pd.read_csv(src, dtype=str, keep_default_na=False)

    # Show original column values before cleaning
    print("Original column value counts:")
    for column in raw.columns:
        print(f"\n{column}:")
        print(raw[column].value_counts())

    df, report = clean(raw)

    df.to_csv(out, index=False)

    print("\nCleaning report")
    for key, value in report.items():
        print(f"  {key}: {value}")

    print(revenue_by_city(df))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python clean_orders.py input.csv output.csv")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])
