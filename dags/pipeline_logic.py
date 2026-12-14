def summarize(rows):
    import pandas as pd
    df = pd.DataFrame(rows)
    if df.empty:
        raise ValueError("No transactions")
    if df.isna().any().any() or df["order_id"].duplicated().any() or (df["amount"] < 0).any():
        raise ValueError("Invalid transactions")
    return df.groupby("branch", as_index=False).agg(
        revenue=("amount", "sum"), orders=("order_id", "count"),
        average_check=("amount", "mean")).to_dict("records")
