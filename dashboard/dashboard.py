import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Transaction Monitoring",
    layout="wide"
)

st.title("Financial Transaction Monitoring System")

st.subheader("Transaction Dashboard")

df = pd.read_csv(
    "data/processed_transactions.csv"
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Transactions",
    len(df)
)

col2.metric(
    "Total Transaction Value",
    f"₹{df['amount'].sum():,.2f}"
)

col3.metric(
    "Total Accounts",
    df["account_id"].nunique()
)

st.subheader("Transaction Records")

st.dataframe(df, use_container_width=True)