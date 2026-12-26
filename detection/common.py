def create_alert(row, rule_name, risk_level, description):
    return {
        "transaction_id": row["transaction_id"],
        "account_id": row["account_id"],
        "amount": row["amount"],
        "timestamp": row["timestamp"],
        "location": row["location"],
        "rule_name": rule_name,
        "risk_level": risk_level,
        "description": description
    }