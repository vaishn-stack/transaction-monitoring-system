# ==================================================
# PROJECT SETTINGS
# ==================================================

PROJECT_NAME = "Enterprise-Grade Intelligent Transaction Monitoring System"
PROJECT_VERSION = "1.0.0"

DATABASE_NAME = "transaction_monitoring.db"

LOG_FILE = "logs/application.log"


# ==================================================
# RISK SCORE CONFIGURATION
# ==================================================

HIGH_VALUE_SCORE = 20
REPEATED_AMOUNT_SCORE = 15
UNUSUAL_TIME_SCORE = 10
FAILED_TRANSACTION_SCORE = 20
ABNORMAL_FREQUENCY_SCORE = 25
LOCATION_ANOMALY_SCORE = 30

LOW_RISK_LIMIT = 25
MEDIUM_RISK_LIMIT = 50
HIGH_RISK_LIMIT = 70


# ==================================================
# DAY 4 - FRAUD DETECTION SETTINGS
# ==================================================

# High Value Transaction
HIGH_VALUE_LIMIT = 100000

# Velocity Detection
VELOCITY_WINDOW_MINUTES = 10
VELOCITY_TRANSACTION_LIMIT = 15

# Repeated Amount Detection
REPEATED_AMOUNT_WINDOW_MINUTES = 10
REPEATED_AMOUNT_LIMIT = 3

# Unusual Transaction Time
UNUSUAL_HOUR_START = 0
UNUSUAL_HOUR_END = 5

# Abnormal Transaction Frequency
FREQUENCY_WINDOW_MINUTES = 60
FREQUENCY_TRANSACTION_LIMIT = 5

# Location Anomaly
LOCATION_WINDOW_MINUTES = 30


if __name__ == "__main__":
    print("Project settings loaded successfully!")