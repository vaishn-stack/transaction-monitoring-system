
import pandas as pd

from analytics.risk_scorer import (
    calculate_risk_score,
    classify_risk,
    score_transactions
)

from analytics.account_analyzer import (
    analyze_account_behavior
)


def create_transactions():

    return pd.DataFrame([
        {
            "transaction_id": "T001",
            "account_id": "A101",
            "amount": 5000,
            "timestamp": "2026-12-25 10:00:00",
            "transaction_type": "UPI",
            "status": "Success",
            "location": "Pune"
        },
        {
            "transaction_id": "T002",
            "account_id": "A101",
            "amount": 500000,
            "timestamp": "2026-12-25 10:20:00",
            "transaction_type": "NEFT",
            "status": "Failed",
            "location": "Mumbai"
        }
    ])


def test_calculate_risk_score():

    score = calculate_risk_score(
        high_value=True,
        failed=True
    )

    assert score == 40


def test_risk_score_maximum_100():

    score = calculate_risk_score(
        high_value=True,
        repeated=True,
        unusual_time=True,
        failed=True,
        abnormal_frequency=True,
        location_anomaly=True
    )

    assert score == 100


def test_classify_low_risk():

    assert classify_risk(10) == "Low Risk"


def test_classify_medium_risk():

    assert classify_risk(25) == "Medium Risk"


def test_classify_high_risk():

    assert classify_risk(50) == "High Risk"


def test_classify_critical_risk():

    assert classify_risk(70) == "Critical Risk"


def test_score_transactions():

    transactions = create_transactions()

    alerts = pd.DataFrame([
        {
            "transaction_id": "T002",
            "rule_name": "HIGH_VALUE_TRANSACTION"
        }
    ])

    result = score_transactions(
        transactions,
        alerts
    )

    assert len(result) == 2

    assert result.loc[
        result["transaction_id"] == "T002",
        "risk_score"
    ].iloc[0] == 40


def test_failed_transaction_scoring():

    transactions = create_transactions()

    alerts = pd.DataFrame(
        columns=["transaction_id", "rule_name"]
    )

    result = score_transactions(
        transactions,
        alerts
    )

    failed_score = result.loc[
        result["transaction_id"] == "T002",
        "risk_score"
    ].iloc[0]

    assert failed_score == 20


def test_account_behavior_analysis():

    transactions = create_transactions()

    alerts = pd.DataFrame([
        {
            "transaction_id": "T002",
            "rule_name": "HIGH_VALUE_TRANSACTION"
        }
    ])

    scored = score_transactions(
        transactions,
        alerts
    )

    result = analyze_account_behavior(scored)

    assert len(result) == 1

    assert result.iloc[0]["account_id"] == "A101"

    assert result.iloc[0]["total_transactions"] == 2

    assert result.iloc[0]["failed_transactions"] == 1


def test_empty_account_analysis():

    result = analyze_account_behavior(
        pd.DataFrame()
    )

    assert result.empty
