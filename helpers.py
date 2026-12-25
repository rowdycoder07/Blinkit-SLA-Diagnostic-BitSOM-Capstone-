import numpy as np
import pandas as pd
from scipy import stats


def load_csv(path):
    """Read a CSV file into a DataFrame (row order exactly as in the file)."""
    return pd.read_csv(path)


def drop_exact_duplicates(df):
    """Drop rows that are exact copies of an earlier row, keeping the FIRST occurrence.
    The remaining rows keep their original order."""
    return df.drop_duplicates(keep="first")


def count_distinct(series):
    """Number of distinct non-blank values in a column."""
    return int(series.dropna().nunique())


def fmt(x):
    """Format a value for a results file: integers as integers, floats with 4 decimals."""
    if isinstance(x, (bool, np.bool_)):
        return "yes" if x else "no"
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    if isinstance(x, (float, np.floating)):
        return f"{float(x):.4f}"
    return str(x)


def welch_test(a, b):
    """Two-sample t-test assuming unequal variances (the same test as Excel's
    'Two-sample assuming unequal variances'), one-tailed for H1: mean(a) < mean(b).
    Returns (mean_a, mean_b, t, df, p_one_tail)."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    t = (a.mean() - b.mean()) / np.sqrt(va + vb)
    dof = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    return a.mean(), b.mean(), t, dof, stats.t.cdf(t, dof)


def ols_report(X, y):
    """Ordinary least squares with an intercept (the same fit as Excel's Data Analysis regression).
    X: DataFrame of numeric columns with no missing values, y: Series.
    Returns (table, r2, n); table has coef, std_err, t, p_value for the intercept and each column."""
    A = np.column_stack([np.ones(len(X)), X.to_numpy(dtype=float)])
    yy = y.to_numpy(dtype=float)
    beta, *_ = np.linalg.lstsq(A, yy, rcond=None)
    resid = yy - A @ beta
    dof = len(yy) - A.shape[1]
    s2 = resid @ resid / dof
    se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
    t = beta / se
    p = 2 * stats.t.sf(np.abs(t), dof)
    r2 = 1 - (resid @ resid) / ((yy - yy.mean()) @ (yy - yy.mean()))
    table = pd.DataFrame({"coef": beta, "std_err": se, "t": t, "p_value": p},
                         index=["intercept"] + list(X.columns))
    return table, r2, len(yy)
