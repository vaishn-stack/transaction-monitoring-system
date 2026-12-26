
import pandas as pd

from config.settings import (
    HIGH_VALUE_SCORE,
    REPEATED_AMOUNT_SCORE,
    UNUSUAL_TIME_SCORE,
    FAILED_TRANSACTION_SCORE,
    ABNORMAL_FREQUENCY_SCORE,
    LOCATION_ANOMALY_SCORE,
    LOW_RISK_LIMIT,
    MEDIUM_RISK_LIMIT,
    HIGH_RISK_LIMIT
)


def calculate_risk_score(
    high_value=False,
    repeated=False,
    unusual_time=False,
    failed=False,
    abnormal_frequency=False,
    location_anomaly=False
):
    score = 0

    if high_value:
        score += HIGH_VALUE_SCORE

    if repeated:
        score += REPEATED_AMOUNT_SCORE

    if unusual_time:
        score += UNUSUAL_TIME_SCORE

    if failed:
        score += FAILED_TRANSACTION_SCORE

    if abnormal_frequency:
        score += ABNORMAL_FREQUENCY_SCORE

    if location_anomaly:
        score += LOCATION_ANOMALY_SCORE

    return min(score, 100)


def classify_risk(score):

    if score >= HIGH_RISK_LIMIT:
        return "Critical Risk"

    elif score >= MEDIUM_RISK_LIMIT:
        return "High Risk"

    elif score >= LOW_RISK_LIMIT:
        return "Medium Risk"

    else:
        return "Low Risk"


def score_transactions(transactions_df, alerts_df):

    if transactions_df is None or transactions_df.empty:
        return pd.DataFrame()

    df = transactions_df.copy()

    if alerts_df is None:
        alerts_df = pd.DataFrame()

    if not alerts_df.empty:
        required_alert_columns = ["transaction_id", "rule_name"]

        missing = [
            col for col in required_alert_columns
            if col not in alerts_df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing alert columns: {missing}"
            )

    # Convert status to lowercase for consistent checking
    df["status"] = (
        df["status"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    # Convert amount into numeric format
    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    # Create alert mapping for every transaction
    alert_mapping = {}

    if not alerts_df.empty:

        for transaction_id, group in alerts_df.groupby(
            "transaction_id"
        ):

            alert_mapping[transaction_id] = set(
                group["rule_name"].dropna().astype(str)
            )

    scores = []
    risk_levels = []
    alert_counts = []

    for _, row in df.iterrows():

        transaction_id = row["transaction_id"]

        rules = alert_mapping.get(
            transaction_id,
            set()
        )

        high_value = (
            "HIGH_VALUE_TRANSACTION" in rules
        )

        repeated = (
            "REPEATED_AMOUNT_TRANSACTION" in rules
        )

        unusual_time = (
            "UNUSUAL_TRANSACTION_TIME" in rules
        )

        failed = (
            row["status"] == "failed"
        )

        abnormal_frequency = (
            "SUDDEN_FREQUENCY_INCREASE" in rules
            or "HIGH_VELOCITY_TRANSACTION" in rules
        )

        location_anomaly = (
            "MULTIPLE_LOCATION_TRANSACTION" in rules
        )

        score = calculate_risk_score(
            high_value=high_value,
            repeated=repeated,
            unusual_time=unusual_time,
            failed=failed,
            abnormal_frequency=abnormal_frequency,
            location_anomaly=location_anomaly
        )

        risk_level = classify_risk(score)

        scores.append(score)
        risk_levels.append(risk_level)
        alert_counts.append(len(rules))

    df["risk_score"] = scores
    df["risk_level"] = risk_levels
    df["alert_count"] = alert_counts

    return df
