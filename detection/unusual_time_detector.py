from detection.common import create_alert
from config.settings import (
    UNUSUAL_HOUR_START,
    UNUSUAL_HOUR_END
)


def detect_unusual_time(df):

    alerts = []

    for _, row in df.iterrows():

        hour = row["timestamp"].hour

        if UNUSUAL_HOUR_START <= hour < UNUSUAL_HOUR_END:

            alert = create_alert(
                row,
                "UNUSUAL_TRANSACTION_TIME",
                "MEDIUM",
                f"Transaction detected at unusual hour: {hour}:00"
            )

            alerts.append(alert)

    return alerts