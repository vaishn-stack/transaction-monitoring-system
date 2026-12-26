from detection.common import create_alert
from config.settings import HIGH_VALUE_LIMIT


def detect_high_value(df):
    alerts = []

    for _, row in df.iterrows():

        if row["amount"] > HIGH_VALUE_LIMIT:

            alert = create_alert(
                row,
                "HIGH_VALUE_TRANSACTION",
                "HIGH",
                f"Transaction amount exceeds {HIGH_VALUE_LIMIT}"
            )

            alerts.append(alert)

    return alerts