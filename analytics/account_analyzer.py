
import pandas as pd

from analytics.risk_scorer import classify_risk


def analyze_account_behavior(scored_df):

    if scored_df is None or scored_df.empty:
        return pd.DataFrame()

    df = scored_df.copy()

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    df["risk_score"] = pd.to_numeric(
        df["risk_score"],
        errors="coerce"
    ).fillna(0)

    df["alert_count"] = pd.to_numeric(
        df["alert_count"],
        errors="coerce"
    ).fillna(0)

    df["status"] = (
        df["status"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    # Group transactions by account
    account_summary = df.groupby("account_id").agg(
        total_transactions=("transaction_id", "count"),

        total_amount=("amount", "sum"),

        average_amount=("amount", "mean"),

        failed_transactions=(
            "status",
            lambda values: (values == "failed").sum()
        ),

        total_alerts=("alert_count", "sum"),

        high_risk_transactions=(
            "risk_score",
            lambda values: (values >= 50).sum()
        ),

        maximum_risk_score=("risk_score", "max")
    ).reset_index()

    # Overall risk level based on maximum transaction score
    account_summary["account_risk_level"] = (
        account_summary["maximum_risk_score"]
        .apply(classify_risk)
    )

    # Format numerical values
    account_summary["total_amount"] = (
        account_summary["total_amount"].round(2)
    )

    account_summary["average_amount"] = (
        account_summary["average_amount"].round(2)
    )

    account_summary = account_summary.sort_values(
        by="maximum_risk_score",
        ascending=False
    ).reset_index(drop=True)

    return account_summary
