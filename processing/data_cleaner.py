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


def clean_transactions(df):

    if df is None or df.empty:
        return pd.DataFrame(), pd.DataFrame()

    df = df.copy()

    # Step 1: Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Step 2: Remove exact duplicate rows
    df = df.drop_duplicates().copy()

    # Step 3: Clean text columns
    text_columns = [
        "transaction_id",
        "account_id",
        "transaction_type",
        "status",
        "location"
    ]

    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()

    # Step 4: Convert data types
    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )

    # Step 5: Identify missing/invalid required values
    rejected_records = []

    for index, row in df.iterrows():
        errors = []

        for col in ["transaction_id", "account_id"]:
            if pd.isna(row[col]) or str(row[col]).strip() == "":
                errors.append(f"Missing {col}")

        if pd.isna(row["amount"]) or row["amount"] <= 0:
            errors.append("Invalid amount")

        if pd.isna(row["timestamp"]):
            errors.append("Invalid timestamp")

        if errors:
            rejected_row = row.to_dict()
            rejected_row["cleaning_rejection_reason"] = "; ".join(errors)
            rejected_records.append(rejected_row)

    rejected_df = pd.DataFrame(rejected_records)

    # Step 6: Keep only records with valid required values
    df = df.dropna(
        subset=["transaction_id", "account_id", "amount", "timestamp"]
    )

    df = df[
        (df["transaction_id"] != "") &
        (df["account_id"] != "") &
        (df["amount"] > 0)
    ].copy()

    # Step 7: Remove duplicate transaction IDs
    df = df.drop_duplicates(
        subset=["transaction_id"],
        keep="first"
    )

    # Step 8: Fill missing optional text values
    optional_columns = [
        "transaction_type",
        "status",
        "location"
    ]

    for col in optional_columns:
        df[col] = df[col].fillna("Unknown")
        df[col] = df[col].replace("", "Unknown")

    # Step 9: Standardize timestamp format
    df["timestamp"] = df["timestamp"].dt.strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # Step 10: Reset row numbering
    df = df.reset_index(drop=True)

    return df, rejected_df