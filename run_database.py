
import logging
import pandas as pd

from pathlib import Path

from database.db_manager import (
    create_tables,
    save_transactions,
    save_fraud_alerts,
    save_account_behavior,
    fetch_data
)


BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    try:

        # Step 1: Create database tables
        create_tables()

        print("\nDatabase tables initialized.")

        # Step 2: Load CSV files
        transactions_file = (
            DATA_DIR / "scored_transactions.csv"
        )

        alerts_file = (
            DATA_DIR / "fraud_alerts.csv"
        )

        accounts_file = (
            DATA_DIR / "account_behavior_summary.csv"
        )

        if not transactions_file.exists():

            raise FileNotFoundError(
                "scored_transactions.csv not found. "
                "Run Day 5 analytics first."
            )

        transactions_df = pd.read_csv(
            transactions_file
        )

        alerts_df = (
            pd.read_csv(alerts_file)
            if alerts_file.exists()
            else pd.DataFrame()
        )

        accounts_df = (
            pd.read_csv(accounts_file)
            if accounts_file.exists()
            else pd.DataFrame()
        )

        # Step 3: Save transactions
        transaction_count = save_transactions(
            transactions_df
        )

        # Step 4: Save fraud alerts
        alert_count = save_fraud_alerts(
            alerts_df
        )

        # Step 5: Save account behavior
        account_count = save_account_behavior(
            accounts_df
        )

        # Step 6: Verify database records
        saved_transactions = fetch_data(
            "transactions"
        )

        saved_alerts = fetch_data(
            "fraud_alerts"
        )

        saved_accounts = fetch_data(
            "account_behavior"
        )

        # Step 7: Display summary
        print("\n========== DAY 6 DATABASE SUMMARY ==========")

        print(
            "Transactions processed:",
            transaction_count
        )

        print(
            "Fraud alerts processed:",
            alert_count
        )

        print(
            "Account records processed:",
            account_count
        )

        print("\nDatabase Record Counts:")

        print(
            "Transactions:",
            len(saved_transactions)
        )

        print(
            "Fraud Alerts:",
            len(saved_alerts)
        )

        print(
            "Account Behavior:",
            len(saved_accounts)
        )

        print("\nDatabase integration completed successfully!")

        print("=============================================")

    except Exception as error:

        logging.exception(
            "Database execution failed: %s",
            error
        )


if __name__ == "__main__":
    main()
