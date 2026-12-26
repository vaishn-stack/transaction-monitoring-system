import pandas as pd

from detection.high_value_detector import detect_high_value
from detection.velocity_detector import detect_velocity
from detection.repeated_amount_detector import detect_repeated_amount
from detection.unusual_time_detector import detect_unusual_time
from detection.frequency_detector import detect_frequency_increase
from detection.location_detector import detect_location_change
from detection.fraud_engine import run_fraud_detection


def create_test_data(
    count=1,
    amount=5000,
    start_time="2026-12-25 10:00:00",
    account_id="A101",
    location="Pune"
):

    timestamps = pd.date_range(
        start=start_time,
        periods=count,
        freq="min"
    )

    return pd.DataFrame({
        "transaction_id": [f"T{i+1:03}" for i in range(count)],
        "account_id": [account_id] * count,
        "amount": [amount] * count,
        "timestamp": timestamps,
        "transaction_type": ["UPI"] * count,
        "status": ["Success"] * count,
        "location": [location] * count
    })


def test_high_value_detection():

    df = create_test_data(amount=150000)

    alerts = detect_high_value(df)

    assert len(alerts) == 1
    assert alerts[0]["risk_level"] == "HIGH"


def test_velocity_detection():

    df = create_test_data(count=15)

    df["timestamp"] = pd.date_range(
        start="2026-12-25 10:00:00",
        periods=15,
        freq="30s"
    )

    alerts = detect_velocity(df)

    assert len(alerts) >= 1


def test_repeated_amount_detection():

    df = create_test_data(
        count=3,
        amount=5000
    )

    alerts = detect_repeated_amount(df)

    assert len(alerts) >= 1


def test_unusual_time_detection():

    df = create_test_data(
        start_time="2026-12-25 02:00:00"
    )

    alerts = detect_unusual_time(df)

    assert len(alerts) == 1


def test_frequency_detection():

    df = create_test_data(count=5)

    alerts = detect_frequency_increase(df)

    assert len(alerts) >= 1


def test_location_change_detection():

    df = pd.DataFrame({
        "transaction_id": ["T001", "T002"],
        "account_id": ["A101", "A101"],
        "amount": [5000, 6000],
        "timestamp": pd.to_datetime([
            "2026-12-25 10:00:00",
            "2026-12-25 10:10:00"
        ]),
        "transaction_type": ["UPI", "UPI"],
        "status": ["Success", "Success"],
        "location": ["Pune", "Mumbai"]
    })

    alerts = detect_location_change(df)

    assert len(alerts) == 1
    assert alerts[0]["risk_level"] == "HIGH"


def test_fraud_engine_returns_dataframe():

    df = create_test_data(amount=150000)

    alerts = run_fraud_detection(df)

    assert isinstance(alerts, pd.DataFrame)
    assert "rule_name" in alerts.columns
    assert len(alerts) >= 1