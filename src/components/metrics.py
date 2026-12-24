import streamlit as st
import pandas as pd


def render_metrics(df: pd.DataFrame) -> None:
    total_borrowers = len(df)
    default_rate = df["Default"].mean() * 100
    avg_loan = df["loan_amnt"].mean()
    avg_fico = df["fico_n"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Borrowers", f"{total_borrowers:,}")
    col2.metric("Historical Default Rate", f"{default_rate:.2f}%")
    col3.metric("Average Loan Amount", f"${avg_loan:,.0f}")
    col4.metric("Average FICO Score", f"{avg_fico:.0f}")