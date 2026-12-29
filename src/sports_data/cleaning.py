"""Shared cleaning helpers for sports dataframes."""

import pandas as pd


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with lowercase column names."""
    result = df.copy()
    result.columns = [str(col).lower() for col in result.columns]
    return result
