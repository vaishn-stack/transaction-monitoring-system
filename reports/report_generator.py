def generate_csv_report(df):

    df.to_csv(
        "reports/transaction_report.csv",
        index=False
    )

    print("CSV Report Generated")
    
def generate_json_report(df):

    df.to_json(
        "reports/transaction_report.json",
        orient="records",
        indent=4
    )

    print("JSON Report Generated")