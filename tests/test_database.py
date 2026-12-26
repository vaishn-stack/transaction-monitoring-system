
import sqlite3
import pandas as pd
import pytest

import database.db_manager as db



@pytest.fixture
def test_database(monkeypatch):

    # Shared in-memory database
    database_uri = (
        "file:day6_test_db?mode=memory&cache=shared"
    )

    # Keep one connection open during the test
    anchor_connection = sqlite3.connect(
        database_uri,
        uri=True
    )

    anchor_connection.row_factory = sqlite3.Row

    # Every database operation gets its own connection
    def create_test_connection():

        connection = sqlite3.connect(
            database_uri,
            uri=True
        )

        connection.row_factory = sqlite3.Row

        return connection

    monkeypatch.setattr(
        db,
        "get_connection",
        create_test_connection
    )

    db.create_tables()

    yield anchor_connection

    anchor_connection.close()


def test_create_tables(test_database):

    cursor = test_database.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
    """)

    tables = {
        row["name"]
        for row in cursor.fetchall()
    }

    assert "transactions" in tables
    assert "fraud_alerts" in tables
    assert "account_behavior" in tables


def test_save_transactions(test_database):

    df = pd.DataFrame([{
        "transaction_id": "T001",
        "account_id": "A101",
        "amount": 5000,
        "timestamp": "2026-12-25 10:00:00",
        "transaction_type": "UPI",
        "status": "Success",
        "location": "Pune",
        "risk_score": 20,
        "risk_level": "Low Risk",
        "alert_count": 1
    }])

    result = db.save_transactions(df)

    assert result == 1

    saved = db.fetch_data("transactions")

    assert len(saved) == 1
    assert saved.iloc[0]["transaction_id"] == "T001"


def test_save_fraud_alerts(test_database):

    df = pd.DataFrame([{
        "transaction_id": "T001",
        "account_id": "A101",
        "amount": 500000,
        "timestamp": "2026-12-25 10:00:00",
        "location": "Pune",
        "rule_name": "HIGH_VALUE_TRANSACTION",
        "risk_level": "HIGH",
        "description": "High transaction amount"
    }])

    result = db.save_fraud_alerts(df)

    assert result == 1

    saved = db.fetch_data("fraud_alerts")

    assert len(saved) == 1


def test_save_account_behavior(test_database):

    df = pd.DataFrame([{
        "account_id": "A101",
        "total_transactions": 5,
        "total_amount": 50000,
        "average_amount": 10000,
        "failed_transactions": 1,
        "total_alerts": 2,
        "high_risk_transactions": 1,
        "maximum_risk_score": 70,
        "account_risk_level": "Critical Risk"
    }])

    result = db.save_account_behavior(df)

    assert result == 1

    saved = db.fetch_data("account_behavior")

    assert len(saved) == 1

    assert (
        saved.iloc[0]["account_risk_level"]
        == "Critical Risk"
    )


def test_empty_dataframe(test_database):

    df = pd.DataFrame()

    assert db.save_transactions(df) == 0

    assert db.save_fraud_alerts(df) == 0

    assert db.save_account_behavior(df) == 0


def test_invalid_table_name(test_database):

    with pytest.raises(ValueError):

        db.fetch_data("invalid_table")


def test_duplicate_transaction_id(test_database):

    df = pd.DataFrame([
        {
            "transaction_id": "T001",
            "account_id": "A101",
            "amount": 5000
        },
        {
            "transaction_id": "T001",
            "account_id": "A101",
            "amount": 6000
        }
    ])

    db.save_transactions(df)

    saved = db.fetch_data("transactions")

    assert len(saved) == 1

    assert saved.iloc[0]["amount"] == 6000
