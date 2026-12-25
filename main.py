import os
import pandas as pd

from ingestion.csv_loader import load_csv
from ingestion.json_loader import load_json
from ingestion.file_validator import validate_data


# Create folders if not available

os.makedirs("data", exist_ok=True)
os.makedirs("logs", exist_ok=True)


def process_file(file_path):

    print("\nProcessing:", file_path)

    # Identify file type

    if file_path.endswith(".csv"):

        df = load_csv(file_path)

    elif file_path.endswith(".json"):

        df = load_json(file_path)

    else:

        print("Unsupported file format")

        return

    if df is None:

        print("File import failed")

        return

    print("Total Imported Records:", len(df))

    # Validate records

    try:

        valid_df, rejected_df = validate_data(df)

    except ValueError as e:

        print("Validation Error:", e)

        return

    # Save valid records

    output_file = "data/valid_transactions.csv"

    if not valid_df.empty:

        valid_df.to_csv(
            output_file,
            index=False
        )

        print("Valid records saved successfully")

    # Save rejected records

    rejected_file = "logs/rejected_records.csv"

    if not rejected_df.empty:

        if os.path.exists(rejected_file):

            old_rejected = pd.read_csv(rejected_file)

            rejected_df = pd.concat(
                [old_rejected, rejected_df],
                ignore_index=True
            )

        rejected_df.to_csv(
            rejected_file,
            index=False
        )

        print("Rejected records logged successfully")

    # Display summary

    print("\n========== IMPORT SUMMARY ==========")

    print("Total Records:", len(df))

    print("Valid Records:", len(valid_df))

    print("Rejected Records:", len(rejected_df))

    print("====================================")


# Run CSV and JSON imports

process_file("data/raw_transactions.csv")

process_file("data/raw_transactions.json")