import pandas as pd

from detection.common import create_alert
from config.settings import (
    REPEATED_AMOUNT_WINDOW_MINUTES,
    REPEATED_AMOUNT_LIMIT
)


def detect_repeated_amount(df):

    alerts = []

    grouped = df.groupby(["account_id", "amount"])

    for (account_id, amount), group in grouped:

        group = group.sort_values("timestamp").reset_index(drop=True)

        for index, row in group.iterrows():

            start_time = (
                row["timestamp"]
                - pd.Timedelta(
                    minutes=REPEATED_AMOUNT_WINDOW_MINUTES
                )
            )

            matching = group[
                (group["timestamp"] >= start_time)
                & (group["timestamp"] <= row["timestamp"])
            ]

            if len(matching) >= REPEATED_AMOUNT_LIMIT:

                alert = create_alert(
                    row,
                    "REPEATED_AMOUNT_TRANSACTION",
                    "MEDIUM",
                    f"Same amount {amount} repeated "
                    f"{len(matching)} times"
                )

                alerts.append(alert)

    return alerts