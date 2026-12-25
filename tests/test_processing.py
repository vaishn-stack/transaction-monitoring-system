import pandas as pd

from processing.data_cleaner import clean_transactions


def sample_data():
    return pd.DataFrame([
        {
            "transaction_id": " T001 ",
            "account_id": " A101 ",
            "amount": "5000",
            "timestamp": "2026-12-25T10:00:00",
            "transaction_type": " UPI ",
            "status": " Success ",
            "location": " Pune "
        }
    ])


def test_clean_valid_transaction():
    cleaned, rejected = clean_transactions(sample_data())

    assert len(cleaned) == 1
    assert len(rejected) == 0


def test_remove_duplicate_transaction_id():
    df = pd.concat(
        [sample_data(), sample_data()],
        ignore_index=True
    )

    cleaned, rejected = clean_transactions(df)

    assert len(cleaned) == 1


def test_trim_spaces():
    cleaned, rejected = clean_transactions(sample_data())

    assert cleaned.iloc[0]["transaction_id"] == "T001"
    assert cleaned.iloc[0]["account_id"] == "A101"
    assert cleaned.iloc[0]["location"] == "Pune"


def test_amount_data_type():
    cleaned, rejected = clean_transactions(sample_data())

    assert pd.api.types.is_numeric_dtype(cleaned["amount"])


def test_timestamp_standardization():
    cleaned, rejected = clean_transactions(sample_data())

    assert cleaned.iloc[0]["timestamp"] == "2026-12-25 10:00:00"


def test_missing_optional_value():
    df = sample_data()
    df.loc[0, "location"] = None

    cleaned, rejected = clean_transactions(df)

    assert cleaned.iloc[0]["location"] == "Unknown"

def test_invalid_amount_rejected():
    df = sample_data()

    # Assign negative amount as string
    df.loc[0, "amount"] = "-100"

    cleaned, rejected = clean_transactions(df)

    assert len(cleaned) == 0
    assert len(rejected) == 1
    assert "Invalid amount" in rejected.iloc[0]["cleaning_rejection_reason"]