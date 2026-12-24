import pandas as pd
import plotly.express as px
import streamlit as st


def render_financial_profile(
    df: pd.DataFrame,
    cluster_column: str = "kmeans_k5",
) -> None:
    st.header("3. Financial Characteristics")

    financial_columns = [
        "revenue",
        "dti_n",
        "loan_amnt",
        "fico_n",
        "emp_length_years",
    ]

    financial_columns = [
        column for column in financial_columns
        if column in df.columns
    ]

    financial_summary = (
        df.groupby(cluster_column)[financial_columns]
        .mean()
        .reset_index()
    )

    st.dataframe(
        financial_summary.round(2),
        use_container_width=True,
        hide_index=True,
    )

    selected_metric = st.selectbox(
        "Explore Financial Metric",
        financial_columns,
    )

    fig = px.bar(
        financial_summary,
        x=cluster_column,
        y=selected_metric,
        color=cluster_column,
        title=f"Average {selected_metric} by Cluster",
    )

    st.plotly_chart(fig, use_container_width=True)