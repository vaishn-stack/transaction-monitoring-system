import pandas as pd

from detection.common import create_alert
from config.settings import LOCATION_WINDOW_MINUTES


def detect_location_change(df):

    alerts = []

    for account_id, group in df.groupby("account_id"):

        group = group.sort_values("timestamp").reset_index(drop=True)

        for index, row in group.iterrows():

            start_time = (
                row["timestamp"]
                - pd.Timedelta(minutes=LOCATION_WINDOW_MINUTES)
            )

            matching = group[
                (group["timestamp"] >= start_time)
                & (group["timestamp"] < row["timestamp"])
            ]

            previous_locations = set(
                matching["location"]
                .dropna()
                .astype(str)
                .str.strip()
            )

            current_location = str(row["location"]).strip()

            if (
                previous_locations
                and current_location
                and current_location not in previous_locations
            ):

                alert = create_alert(
                    row,
                    "MULTIPLE_LOCATION_TRANSACTION",
                    "HIGH",
                    f"Different transaction location detected: "
                    f"{current_location}"
                )

                alerts.append(alert)

    return alerts