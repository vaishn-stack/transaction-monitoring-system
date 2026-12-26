import pandas as pd

from detection.common import create_alert
from config.settings import (
    FREQUENCY_WINDOW_MINUTES,
    FREQUENCY_TRANSACTION_LIMIT
)


def detect_frequency_increase(df):

    alerts = []

    for account_id, group in df.groupby("account_id"):

        group = group.sort_values("timestamp").reset_index(drop=True)

        for index, row in group.iterrows():

            start_time = (
                row["timestamp"]
                - pd.Timedelta(minutes=FREQUENCY_WINDOW_MINUTES)
            )

            matching = group[
                (group["timestamp"] >= start_time)
                & (group["timestamp"] <= row["timestamp"])
            ]

            if len(matching) >= FREQUENCY_TRANSACTION_LIMIT:

                alert = create_alert(
                    row,
                    "SUDDEN_FREQUENCY_INCREASE",
                    "MEDIUM",
                    f"{len(matching)} transactions detected "
                    f"within {FREQUENCY_WINDOW_MINUTES} minutes"
                )

                alerts.append(alert)

    return alerts