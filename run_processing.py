import os
import pandas as pd

from ingestion.csv_loader import load_csv
from ingestion.json_loader import load_json
from ingestion.file_validator import validate_data
from processing.data_cleaner import clean_transactions


os.makedirs("data", exist_ok=True)
os.makedirs("logs", exist_ok=True)


def get_valid_data(file_path):

    if file_path.endswith(".csv"):
        df = load_csv(file_path)

    elif file_path.endswith(".json"):
        df = load_json(file_path)

    else:
        print("Unsupported file format:", file_path)
        return pd.DataFrame()

    if df is None:
        return pd.DataFrame()

    valid_df, rejected_df = validate_data(df)

    print(f"\nFile: {file_path}")
    print(f"Imported: {len(df)}")
    print(f"Valid: {len(valid_df)}")
    print(f"Rejected: {len(rejected_df)}")

    return valid_df


def main():

    print("\n========== DAY 3 DATA CLEANING ==========")

    csv_data = get_valid_data("data/raw_transactions.csv")
    json_data = get_valid_data("data/raw_transactions.json")

    # Combine CSV and JSON valid records
    combined_df = pd.concat(
        [csv_data, json_data],
        ignore_index=True
    )

    print("\nTotal valid records before cleaning:", len(combined_df))

    # Run cleaning module
    cleaned_df, rejected_df = clean_transactions(combined_df)

    # Export cleaned data
    cleaned_df.to_csv(
        "data/cleaned_transactions.csv",
        index=False
    )

    # Export cleaning rejected records
    rejected_df.to_csv(
        "logs/cleaning_rejected_records.csv",
        index=False
    )

    print("\n========== CLEANING SUMMARY ==========")
    print("Records before cleaning:", len(combined_df))
    print("Cleaned records:", len(cleaned_df))
    print("Cleaning rejected records:", len(rejected_df))
    print("======================================")

    print("\nCleaned data saved successfully!")
    print("File: data/cleaned_transactions.csv")


if __name__ == "__main__":
    main()