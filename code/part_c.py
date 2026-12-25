"""Part C - What drives delivery time, three fixes sized, and what the model misses.

Run from the repository root, after part_b.py:  python3 code/part_c.py
Writes  outputs/part_c_results.txt, outputs/part_c_regression.csv,
        outputs/part_c_residual_by_cluster.csv
"""
import os
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "code")

from helpers import ols_report
from part_a import build_clean_table, write_results

ALL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
FINAL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg"]
RESIDUAL_FLAG = 0.5


def build_part_c(df):
    """Return (regression_table, residual_table, results) for Part C."""
    df = df.copy()
    y = df["delivery_min"]

    # C.1 step 1 - correlation check for double counting.
    corr = df[ALL_PREDICTORS].corr()

    # C.1 step 2 - full model on all five predictors.
    full_table, full_r2, _ = ols_report(df[ALL_PREDICTORS], y)

    # C.1 step 3 - final model without riders_per_open_order.
    table, r2, n = ols_report(df[FINAL_PREDICTORS], y)
    coef = table["coef"]

    # C.2 - size the three fixes (minutes saved over the four weeks).
    evening_peak_orders = int(df["evening_peak"].sum())
    fruits_veg_orders = int(df["fruits_veg"].sum())
    fixes = {
        "evening_peak_capacity": coef["evening_peak"] * evening_peak_orders,
        "fruits_veg_picking": coef["fruits_veg"] * fruits_veg_orders,
        "shorter_radius_0_5km": coef["distance_km"] * 0.5 * n,
    }
    ranked = sorted(fixes.items(), key=lambda kv: kv[1], reverse=True)

    # C.2 - residuals: what the final model does not explain.
    def predict(row):
        return (coef["intercept"]
                + coef["items"] * row["items"]
                + coef["distance_km"] * row["distance_km"]
                + coef["evening_peak"] * row["evening_peak"]
                + coef["fruits_veg"] * row["fruits_veg"])

    df["prediction"] = df.apply(predict, axis=1)
    df["residual"] = df["delivery_min"] - df["prediction"]
    residual_table = df.groupby("cluster")["residual"].mean().sort_values(ascending=False).to_frame()

    flagged = sorted(residual_table.index[residual_table["residual"] > RESIDUAL_FLAG])
    flagged_text = "; ".join(flagged) if flagged else "none"

    results = [
        ("corr_riders_evening_peak", float(corr.loc["riders_per_open_order", "evening_peak"])),
        ("corr_items_distance", float(corr.loc["items", "distance_km"])),
        ("full_model_r2", float(full_r2)),
        ("full_model_coef_evening_peak", float(full_table.loc["evening_peak", "coef"])),
        ("full_model_coef_riders", float(full_table.loc["riders_per_open_order", "coef"])),
        ("model_n", int(n)),
        ("model_r2", float(r2)),
    ]
    for term in ["intercept"] + FINAL_PREDICTORS:
        results += [
            (f"coef_{term}", float(table.loc[term, "coef"])),
            (f"p_{term}", float(table.loc[term, "p_value"])),
        ]
    for rank, (fix, minutes) in enumerate(ranked, start=1):
        results += [
            (f"fix_rank_{rank}", fix),
            (f"fix_rank_{rank}_minutes_saved", float(minutes)),
        ]
    results += [
        ("clusters_flagged_residual_gt_0_5", flagged_text),
        ("top_residual_cluster", residual_table.index[0]),
        ("top_residual_cluster_mean", float(residual_table["residual"].iloc[0])),
    ]
    return table, residual_table, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, clean, _ = build_clean_table()
    table, residual_table, results = build_part_c(clean)

    table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    residual_table.to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f")
    write_results("outputs/part_c_results.txt", results)
    print(open("outputs/part_c_results.txt").read())
