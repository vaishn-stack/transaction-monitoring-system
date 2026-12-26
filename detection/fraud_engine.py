import pandas as pd

from detection.high_value_detector import detect_high_value
from detection.velocity_detector import detect_velocity
from detection.repeated_amount_detector import detect_repeated_amount
from detection.unusual_time_detector import detect_unusual_time
from detection.frequency_detector import detect_frequency_increase
from detection.location_detector import detect_location_change


ALERT_COLUMNS = [
    "transaction_id",
    "account_id",
    "amount",
    "timestamp",
    "location",
    "rule_name",
    "risk_level",
    "description"
]


def run_fraud_detection(df):

    if df is None or df.empty:
        return pd.DataFrame(columns=ALERT_COLUMNS)

    df = df.copy()

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    df = df.dropna(
        subset=["transaction_id", "account_id", "amount", "timestamp"]
    )

    all_alerts = []

    all_alerts.extend(detect_high_value(df))
    all_alerts.extend(detect_velocity(df))
    all_alerts.extend(detect_repeated_amount(df))
    all_alerts.extend(detect_unusual_time(df))
    all_alerts.extend(detect_frequency_increase(df))
    all_alerts.extend(detect_location_change(df))

    alerts_df = pd.DataFrame(
        all_alerts,
        columns=ALERT_COLUMNS
    )

    if not alerts_df.empty:
        alerts_df = alerts_df.drop_duplicates(
            subset=["transaction_id", "rule_name"]
        )

    return alerts_df.reset_index(drop=True)