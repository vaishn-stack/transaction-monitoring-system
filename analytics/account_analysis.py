def account_summary(df):

    summary = df.groupby(
        "account_id"
    ).agg(
        total_transactions=("transaction_id", "count"),
        total_amount=("amount", "sum"),
        average_amount=("amount", "mean")
    )

    return summary