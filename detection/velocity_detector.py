import pandas as pd

from detection.common import create_alert
from config.settings import (
    VELOCITY_WINDOW_MINUTES,
    VELOCITY_TRANSACTION_LIMIT
)


def detect_velocity(df):

    alerts = []

    for account_id, group in df.groupby("account_id"):

        group = group.sort_values("timestamp").reset_index(drop=True)

        for index, row in group.iterrows():

            start_time = (
                row["timestamp"]
                - pd.Timedelta(minutes=VELOCITY_WINDOW_MINUTES)
            )

            matching = group[
                (group["timestamp"] >= start_time)
                & (group["timestamp"] <= row["timestamp"])
            ]

            if len(matching) >= VELOCITY_TRANSACTION_LIMIT:

                alert = create_alert(
                    row,
                    "HIGH_VELOCITY_TRANSACTION",
                    "HIGH",
                    f"{len(matching)} transactions detected within "
                    f"{VELOCITY_WINDOW_MINUTES} minutes"
                )

                alerts.append(alert)

    return alerts