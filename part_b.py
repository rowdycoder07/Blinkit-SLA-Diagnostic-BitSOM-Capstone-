"""Part B - Where the 10-minute promise breaks, and is it real?

Run from the repository root, after part_a.py:  python3 code/part_b.py
Writes  outputs/part_b_results.txt and four tables:
        part_b_cell_table.csv, part_b_band_table.csv,
        part_b_category_table.csv, part_b_cluster_table.csv
"""
import os
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd

from helpers import welch_test
from part_a import build_clean_table, write_results

ALPHA = 0.05
MIN_CELL_ORDERS = 150


def summary_table(df, key):
    """orders, on_time_pct and mean_delivery_min per value of one key column,
    sorted by on_time_pct ascending (worst first)."""
    table = pd.DataFrame({
        "orders": df.groupby(key)["on_time"].count(),
        "on_time_pct": df.groupby(key)["on_time"].mean() * 100,
        "mean_delivery_min": df.groupby(key)["delivery_min"].mean(),
    })
    return table.sort_values(by="on_time_pct", ascending=True)


def build_part_b(df):
    """Return (tables, results, bottleneck_cells) for Part B."""
    df = df.copy()
    df["cell"] = df["cluster"] + " | " + df["band"]

    cell_table = summary_table(df, "cell")
    cell_table = cell_table[cell_table["orders"] >= MIN_CELL_ORDERS]
    band_table = summary_table(df, "band")
    category_table = summary_table(df, "category")
    cluster_table = summary_table(df, "cluster")

    bottlenecks = list(cell_table.index[:3])
    in_bottleneck = df["cell"].isin(bottlenecks)
    bottleneck_orders = int(in_bottleneck.sum())

    # Test 1: a = orders NOT in the bottleneck cells, b = orders in them.
    t1 = welch_test(df.loc[~in_bottleneck, "delivery_min"], df.loc[in_bottleneck, "delivery_min"])
    # Test 2 (control): a = Thane orders, b = Powai orders.
    t2 = welch_test(df.loc[df["cluster"] == "Thane", "delivery_min"],
                    df.loc[df["cluster"] == "Powai", "delivery_min"])

    results = [
        ("cells_with_150_or_more", len(cell_table)),
        ("bottleneck_1", cell_table.index[0]),
        ("bottleneck_1_on_time_pct", float(cell_table["on_time_pct"].iloc[0])),
        ("bottleneck_2", cell_table.index[1]),
        ("bottleneck_2_on_time_pct", float(cell_table["on_time_pct"].iloc[1])),
        ("bottleneck_3", cell_table.index[2]),
        ("bottleneck_3_on_time_pct", float(cell_table["on_time_pct"].iloc[2])),
        ("fourth_lowest_cell", cell_table.index[3]),
        ("fourth_lowest_on_time_pct", float(cell_table["on_time_pct"].iloc[3])),
        ("lowest_band", band_table.index[0]),
        ("lowest_band_on_time_pct", float(band_table["on_time_pct"].iloc[0])),
        ("lowest_category", category_table.index[0]),
        ("lowest_category_on_time_pct", float(category_table["on_time_pct"].iloc[0])),
        ("lowest_cluster", cluster_table.index[0]),
        ("lowest_cluster_on_time_pct", float(cluster_table["on_time_pct"].iloc[0])),
        ("bottleneck_orders", bottleneck_orders),
    ]
    for n, (mean_a, mean_b, t, dof, p) in ((1, t1), (2, t2)):
        results += [
            (f"test{n}_mean_a", float(mean_a)),
            (f"test{n}_mean_b", float(mean_b)),
            (f"test{n}_t", float(t)),
            (f"test{n}_df", float(dof)),
            (f"test{n}_p_one_tail", float(p)),
            (f"test{n}_reject_h0", bool(p < ALPHA)),
        ]

    tables = {
        "cell": cell_table,
        "band": band_table,
        "category": category_table,
        "cluster": cluster_table,
    }
    return tables, results, bottlenecks


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, clean, _ = build_clean_table()
    tables, results, _ = build_part_b(clean)

    for key, table in tables.items():
        table.to_csv(f"outputs/part_b_{key}_table.csv", index_label=key, float_format="%.4f")
    write_results("outputs/part_b_results.txt", results)
    print(open("outputs/part_b_results.txt").read())
