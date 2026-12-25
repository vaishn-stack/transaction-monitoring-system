import pandas as pd

REQUIRED_COLUMNS = [
    "transaction_id",
    "account_id",
    "amount",
    "timestamp",
    "transaction_type",
    "status",
    "location"
]


def validate_data(df):

    valid_records = []
    rejected_records = []

    seen_ids = set()

    if df is None:

        return pd.DataFrame(), pd.DataFrame()

    # Check mandatory columns

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    for index, row in df.iterrows():

        errors = []

        # Transaction ID validation

        transaction_id = row["transaction_id"]

        if pd.isna(transaction_id) or str(transaction_id).strip() == "":
            errors.append("Missing Transaction ID")

        else:

            transaction_id = str(transaction_id).strip()

            if transaction_id in seen_ids:
                errors.append("Duplicate Transaction ID")
            else:
                seen_ids.add(transaction_id)

        # Account ID validation

        account_id = row["account_id"]

        if pd.isna(account_id) or str(account_id).strip() == "":
            errors.append("Missing Account ID")

        # Amount validation

        try:

            amount = float(row["amount"])

            if amount <= 0:
                errors.append("Invalid Amount")

        except (ValueError, TypeError):
            errors.append("Invalid Amount")

        # Timestamp validation

        timestamp = pd.to_datetime(
            row["timestamp"],
            errors="coerce"
        )

        if pd.isna(timestamp):
            errors.append("Invalid Timestamp")

        # Store rejected records

        if errors:

            rejected_row = row.to_dict()

            rejected_row["rejection_reason"] = "; ".join(errors)

            rejected_row["source_row"] = index + 1

            rejected_records.append(rejected_row)

        else:

            valid_row = row.to_dict()

            valid_row["amount"] = float(row["amount"])

            valid_row["timestamp"] = timestamp

            valid_records.append(valid_row)

    valid_df = pd.DataFrame(valid_records)

    rejected_df = pd.DataFrame(rejected_records)

    return valid_df, rejected_df