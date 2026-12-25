"""Part A - Load, fingerprint and clean the Blinkit order data.

Run from the repository root:  python3 code/part_a.py
Reads   data/orders_raw.csv
Writes  outputs/fingerprint.txt, outputs/part_a_results.txt

Parts B and C import build_clean_table() from this file. The lines that write
files sit under `if __name__ == "__main__":` so importing does not rewrite them.
"""
import os
import sys

sys.path.insert(0, ".")

import pandas as pd

from helpers import count_distinct, drop_exact_duplicates, fmt, load_csv

RAW_PATH = "data/orders_raw.csv"

CLUSTER_LOOKUP = {
    "andheri": "Andheri",
    "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "white field": "Whitefield",
    "hsr": "HSR Layout",
    "hsr layout": "HSR Layout",
}


def clean_cluster(text):
    """Strip spaces, lower-case, then look up the standard cluster name."""
    return CLUSTER_LOOKUP[text.strip().lower()]


def clean_category(text):
    """Strip spaces, lower-case, replace 'and' by '&', then title-case."""
    return text.strip().lower().replace("and", "&").title()


def hour_from_ts(ts):
    """Hour as an integer, taken from the text 'YYYY-MM-DD HH:MM:SS'."""
    return int(ts[11:13])


def band_from_hour(hour):
    """Time band for an order hour: Morning 6-10, Lunch 11-14, Afternoon 15-18, Evening 19-22."""
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    if 19 <= hour <= 22:
        return "Evening"
    return None


def build_clean_table(path=RAW_PATH):
    """Apply the six pinned cleaning rules in order.

    Returns (raw, clean, results) where results is the ordered list of
    (key, value) pairs for outputs/part_a_results.txt.
    """
    raw = load_csv(path)
    raw_rows = len(raw)

    # Rule 1 - Duplicates: drop exact copies, keep the first, keep row order.
    df = drop_exact_duplicates(raw).copy()
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # Rule 2 - Count the defects on the de-duplicated table, before any change.
    blank_delivery_min = int(df["delivery_min"].isna().sum())
    impossible_delivery = int((df["delivery_min"] > 90).sum())
    impossible_distance = int((df["distance_km"] > 10).sum())
    distinct_cluster_spellings_before = count_distinct(df["cluster"])
    distinct_category_spellings_before = count_distinct(df["category"])

    # Rule 3 - Standardise the text.
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    distinct_cluster_after = count_distinct(df["cluster"])
    distinct_category_after = count_distinct(df["category"])
    assert distinct_cluster_after == 6, distinct_cluster_after
    assert distinct_category_after == 5, distinct_category_after

    # Rule 4 - Impossible values -> median of the valid values.
    # Both medians are computed BEFORE anything is replaced. Blank cells are
    # neither valid nor impossible (comparisons with a blank are False).
    median_valid_delivery = df.loc[df["delivery_min"] <= 90, "delivery_min"].median()
    median_valid_distance = df.loc[df["distance_km"] <= 10, "distance_km"].median()
    bad_delivery = df["delivery_min"] > 90
    bad_distance = df["distance_km"] > 10
    df.loc[bad_delivery, "delivery_min"] = median_valid_delivery
    df.loc[bad_distance, "distance_km"] = median_valid_distance

    # Rule 5 - Drop blank delivery times (no other column has blanks).
    df = df.dropna()
    rows_clean = len(df)

    # Rule 6 - Derived columns.
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(hour_from_ts)
    df["band"] = df["order_hour"].map(band_from_hour)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)
    assert df["band"].notna().all()

    results = [
        ("raw_rows", raw_rows),
        ("duplicate_rows", duplicate_rows),
        ("rows_after_dedupe", rows_after_dedupe),
        ("blank_delivery_min", blank_delivery_min),
        ("impossible_delivery", impossible_delivery),
        ("impossible_distance", impossible_distance),
        ("distinct_cluster_spellings_before", distinct_cluster_spellings_before),
        ("distinct_category_spellings_before", distinct_category_spellings_before),
        ("distinct_cluster_after", distinct_cluster_after),
        ("distinct_category_after", distinct_category_after),
        ("median_valid_delivery", float(median_valid_delivery)),
        ("median_valid_distance", float(median_valid_distance)),
        ("rows_clean", rows_clean),
        ("distinct_order_dates", count_distinct(df["order_date"])),
        ("orders_mumbai", int((df["city"] == "Mumbai").sum())),
        ("orders_bengaluru", int((df["city"] == "Bengaluru").sum())),
        ("on_time_pct", float(df["on_time"].mean() * 100)),
        ("on_time_pct_strict", float(df["on_time_strict"].mean() * 100)),
        ("mean_delivery_min", float(df["delivery_min"].mean())),
        ("median_delivery_min", float(df["delivery_min"].median())),
        ("fruits_veg_orders", int(df["fruits_veg"].sum())),
        ("evening_peak_orders", int(df["evening_peak"].sum())),
    ]
    return raw, df, results


def write_results(path, results):
    """Write one 'key = value' line per key, formatted with fmt()."""
    with open(path, "w") as f:
        for key, value in results:
            f.write(f"{key} = {fmt(value)}\n")


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    raw, clean, results = build_clean_table()

    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"orders_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of items = {int(raw['items'].sum())}\n")
        f.write(f"sum of store_id = {int(raw['store_id'].sum())}\n")

    write_results("outputs/part_a_results.txt", results)
    print(open("outputs/fingerprint.txt").read())
    print(open("outputs/part_a_results.txt").read())
