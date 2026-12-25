import pandas as pd
import pytest

from ingestion.file_validator import validate_data


def sample_data():
    return pd.DataFrame([
        {
            "transaction_id": "T001",
            "account_id": "A101",
            "amount": 5000,
            "timestamp": "2026-12-25 10:00:00",
            "transaction_type": "UPI",
            "status": "Success",
            "location": "Pune"
        }
    ])


def test_valid_transaction():
    df = sample_data()

    valid, rejected = validate_data(df)

    assert len(valid) == 1
    assert len(rejected) == 0


def test_missing_account_id():
    df = sample_data()
    df.loc[0, "account_id"] = None

    valid, rejected = validate_data(df)

    assert len(valid) == 0
    assert len(rejected) == 1
    assert "Missing Account ID" in rejected.iloc[0]["rejection_reason"]


def test_negative_amount():
    df = sample_data()
    df.loc[0, "amount"] = -500

    valid, rejected = validate_data(df)

    assert len(valid) == 0
    assert len(rejected) == 1
    assert "Invalid Amount" in rejected.iloc[0]["rejection_reason"]


def test_invalid_timestamp():
    df = sample_data()
    df.loc[0, "timestamp"] = "invalid-date"

    valid, rejected = validate_data(df)

    assert len(valid) == 0
    assert len(rejected) == 1
    assert "Invalid Timestamp" in rejected.iloc[0]["rejection_reason"]


def test_duplicate_transaction_id():
    df = pd.concat([sample_data(), sample_data()], ignore_index=True)

    valid, rejected = validate_data(df)

    assert len(valid) == 1
    assert len(rejected) == 1
    assert "Duplicate Transaction ID" in rejected.iloc[0]["rejection_reason"]


def test_missing_required_column():
    df = sample_data().drop(columns=["account_id"])

    with pytest.raises(ValueError):
        validate_data(df)


def test_empty_dataframe():
    df = pd.DataFrame(columns=[
        "transaction_id", "account_id", "amount", "timestamp",
        "transaction_type", "status", "location"
    ])

    valid, rejected = validate_data(df)

    assert len(valid) == 0
    assert len(rejected) == 0