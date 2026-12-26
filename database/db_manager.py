
import sqlite3
import logging
import pandas as pd

from pathlib import Path
from config.settings import DATABASE_NAME


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database path
DATABASE_PATH = BASE_DIR / DATABASE_NAME


def get_connection():

    try:

        connection = sqlite3.connect(DATABASE_PATH)

        connection.row_factory = sqlite3.Row

        return connection

    except sqlite3.Error as error:

        logging.error(
            "Database connection failed: %s",
            error
        )

        raise


def create_tables():

    connection = get_connection()

    try:

        cursor = connection.cursor()

        # Transactions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (

                transaction_id TEXT PRIMARY KEY,

                account_id TEXT,

                amount REAL,

                timestamp TEXT,

                transaction_type TEXT,

                status TEXT,

                location TEXT,

                risk_score INTEGER,

                risk_level TEXT,

                alert_count INTEGER

            )
        """)

        # Fraud alerts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS fraud_alerts (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                transaction_id TEXT,

                account_id TEXT,

                amount REAL,

                timestamp TEXT,

                location TEXT,

                rule_name TEXT,

                risk_level TEXT,

                description TEXT,

                UNIQUE(transaction_id, rule_name)

            )
        """)

        # Account behavior table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS account_behavior (

                account_id TEXT PRIMARY KEY,

                total_transactions INTEGER,

                total_amount REAL,

                average_amount REAL,

                failed_transactions INTEGER,

                total_alerts INTEGER,

                high_risk_transactions INTEGER,

                maximum_risk_score INTEGER,

                account_risk_level TEXT

            )
        """)

        connection.commit()

        logging.info(
            "Database tables created successfully."
        )

    except sqlite3.Error as error:

        connection.rollback()

        logging.error(
            "Table creation failed: %s",
            error
        )

        raise

    finally:

        connection.close()


def save_transactions(df):

    if df is None or df.empty:
        return 0

    columns = [
        "transaction_id",
        "account_id",
        "amount",
        "timestamp",
        "transaction_type",
        "status",
        "location",
        "risk_score",
        "risk_level",
        "alert_count"
    ]

    df = df.copy()

    # Add missing optional columns
    for column in columns:

        if column not in df.columns:
            df[column] = None

    df = df[columns]

    df = df.astype(object).where(
        pd.notna(df),
        None
    )

    records = list(
        df.itertuples(index=False, name=None)
    )

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR REPLACE INTO transactions (
                transaction_id,
                account_id,
                amount,
                timestamp,
                transaction_type,
                status,
                location,
                risk_score,
                risk_level,
                alert_count
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, records)

        connection.commit()

        logging.info(
            "%s transactions saved.",
            len(records)
        )

        return len(records)

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()


def save_fraud_alerts(df):

    if df is None or df.empty:
        return 0

    columns = [
        "transaction_id",
        "account_id",
        "amount",
        "timestamp",
        "location",
        "rule_name",
        "risk_level",
        "description"
    ]

    df = df.copy()

    for column in columns:

        if column not in df.columns:
            df[column] = None

    df = df[columns]

    df = df.astype(object).where(
        pd.notna(df),
        None
    )

    records = list(
        df.itertuples(index=False, name=None)
    )

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR IGNORE INTO fraud_alerts (
                transaction_id,
                account_id,
                amount,
                timestamp,
                location,
                rule_name,
                risk_level,
                description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, records)

        connection.commit()

        logging.info(
            "%s fraud alerts processed.",
            len(records)
        )

        return len(records)

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()


def save_account_behavior(df):

    if df is None or df.empty:
        return 0

    columns = [
        "account_id",
        "total_transactions",
        "total_amount",
        "average_amount",
        "failed_transactions",
        "total_alerts",
        "high_risk_transactions",
        "maximum_risk_score",
        "account_risk_level"
    ]

    df = df.copy()

    for column in columns:

        if column not in df.columns:
            df[column] = None

    df = df[columns]

    df = df.astype(object).where(
        pd.notna(df),
        None
    )

    records = list(
        df.itertuples(index=False, name=None)
    )

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR REPLACE INTO account_behavior (
                account_id,
                total_transactions,
                total_amount,
                average_amount,
                failed_transactions,
                total_alerts,
                high_risk_transactions,
                maximum_risk_score,
                account_risk_level
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, records)

        connection.commit()

        logging.info(
            "%s account records saved.",
            len(records)
        )

        return len(records)

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()


def fetch_data(table_name):

    allowed_tables = {
        "transactions",
        "fraud_alerts",
        "account_behavior"
    }

    if table_name not in allowed_tables:

        raise ValueError(
            "Invalid database table name."
        )

    connection = get_connection()

    try:

        query = f"SELECT * FROM {table_name}"

        df = pd.read_sql_query(
            query,
            connection
        )

        return df

    finally:

        connection.close()


if __name__ == "__main__":

    logging.basicConfig(level=logging.INFO)

    create_tables()

    print("Database initialized successfully!")
    print("Database location:", DATABASE_PATH)
