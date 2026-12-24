import pandas as pd
import plotly.express as px
import streamlit as st


def render_default_analysis(
    df: pd.DataFrame,
    cluster_column: str = "kmeans_k5",
) -> None:
    st.header("2. Historical Default Analysis")

    default_by_cluster = (
        df.groupby(cluster_column)["Default"]
        .mean()
        .mul(100)
        .reset_index(name="Default Rate")
    )

    fig = px.bar(
        default_by_cluster,
        x=cluster_column,
        y="Default Rate",
        color="Default Rate",
        text_auto=".2f",
        title="Historical Default Rate by Cluster",
        labels={"Default Rate": "Default Rate (%)"},
    )

    st.plotly_chart(fig, use_container_width=True)