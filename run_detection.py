import os
import logging
import pandas as pd

from detection.fraud_engine import run_fraud_detection


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(
            "logs/application.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)


def main():

    input_file = "data/cleaned_transactions.csv"
    output_file = "data/fraud_alerts.csv"

    os.makedirs("data", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    try:

        if not os.path.exists(input_file):
            logging.error(
                "Cleaned transaction file not found. "
                "Please complete Day 3 first."
            )
            return

        df = pd.read_csv(input_file)

        if df.empty:
            logging.warning("No transactions available for detection.")
            return

        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            errors="coerce"
        )

        logging.info(
            "Total transactions loaded: %s",
            len(df)
        )

        alerts_df = run_fraud_detection(df)

        alerts_df.to_csv(
            output_file,
            index=False
        )

        logging.info(
            "Fraud detection completed successfully."
        )

        print("\n========== FRAUD DETECTION SUMMARY ==========")

        print("Total Transactions:", len(df))
        print("Total Alerts Generated:", len(alerts_df))

        if not alerts_df.empty:

            print("\nAlerts by Risk Level:")

            print(
                alerts_df["risk_level"].value_counts()
            )

            print("\nAlerts by Detection Rule:")

            print(
                alerts_df["rule_name"].value_counts()
            )

        else:
            print("No suspicious transactions detected.")

        print("\nFraud alerts saved to:", output_file)

        print("=============================================")

    except Exception as error:

        logging.exception(
            "Fraud detection failed: %s",
            error
        )


if __name__ == "__main__":
    main()