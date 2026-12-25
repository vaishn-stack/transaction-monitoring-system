import sqlite3

conn = sqlite3.connect(
    "transaction_monitoring.db"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (

    transaction_id TEXT PRIMARY KEY,
    account_id TEXT,
    amount REAL,
    timestamp TEXT,
    transaction_type TEXT,
    status TEXT,
    location TEXT

)
""")

conn.commit()
conn.close()