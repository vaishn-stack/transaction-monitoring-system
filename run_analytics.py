
import os
import logging
import pandas as pd

from analytics.risk_scorer import score_transactions
from analytics.account_analyzer import analyze_account_behavior


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    transactions_file = "data/cleaned_transactions.csv"
    alerts_file = "data/fraud_alerts.csv"

    scored_output = "data/scored_transactions.csv"

    account_output = (
        "data/account_behavior_summary.csv"
    )

    os.makedirs("data", exist_ok=True)

    try:

        # Check input file
        if not os.path.exists(transactions_file):
            logging.error(
                "Cleaned transactions file not found."
            )
            return

        # Load cleaned transactions
        transactions_df = pd.read_csv(
            transactions_file
        )

        # Load fraud alerts if available
        if os.path.exists(alerts_file):

            alerts_df = pd.read_csv(
                alerts_file
            )

        else:

            alerts_df = pd.DataFrame(
                columns=["transaction_id", "rule_name"]
            )

        logging.info(
            "Transactions loaded: %s",
            len(transactions_df)
        )

        logging.info(
            "Fraud alerts loaded: %s",
            len(alerts_df)
        )

        # Step 1: Risk scoring
        scored_df = score_transactions(
            transactions_df,
            alerts_df
        )

        # Save scored transactions
        scored_df.to_csv(
            scored_output,
            index=False
        )

        logging.info(
            "Transaction risk scoring completed."
        )

        # Step 2: Account behavior analysis
        account_df = analyze_account_behavior(
            scored_df
        )

        # Save account summary
        account_df.to_csv(
            account_output,
            index=False
        )

        logging.info(
            "Account behavior analysis completed."
        )

        # Display summary
        print("\n========== DAY 5 ANALYTICS SUMMARY ==========")

        print(
            "Total Transactions:",
            len(scored_df)
        )

        print(
            "Total Accounts:",
            len(account_df)
        )

        print("\nRisk Level Distribution:")

        if not scored_df.empty:
            print(
                scored_df["risk_level"].value_counts()
            )

        print("\nAccount Risk Summary:")

        if not account_df.empty:
            print(
                account_df[
                    [
                        "account_id",
                        "total_transactions",
                        "maximum_risk_score",
                        "account_risk_level"
                    ]
                ].to_string(index=False)
            )

        print("\nGenerated Files:")

        print(scored_output)
        print(account_output)

        print("=============================================")

    except Exception as error:

        logging.exception(
            "Analytics execution failed: %s",
            error
        )


if __name__ == "__main__":
    main()
