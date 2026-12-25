import pandas as pd

def detect_high_value(df, limit=100000):

    suspicious = df[
        df["amount"] > limit
    ]

    return suspicious

def detect_rapid_transactions(df):

    df = df.copy()

    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    df = df.sort_values("timestamp")

    results = []

    for account, group in df.groupby("account_id"):

        group = group.reset_index(drop=True)

        for i in range(len(group)):

            start = group.loc[i, "timestamp"]

            end = start + pd.Timedelta(minutes=10)

            count = group[
                (group["timestamp"] >= start) &
                (group["timestamp"] <= end)
            ].shape[0]

            if count >= 15:
                results.append(account)
                break

    return list(set(results))