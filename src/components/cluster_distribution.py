import pandas as pd
import plotly.express as px
import streamlit as st


def render_cluster_distribution(
    df: pd.DataFrame,
    cluster_column: str = "kmeans_k5",
) -> None:
    st.header("1. Credit Cluster Distribution")

    cluster_counts = (
        df[cluster_column]
        .value_counts()
        .sort_index()
        .rename_axis("Cluster")
        .reset_index(name="Borrowers")
    )

    fig = px.bar(
        cluster_counts,
        x="Cluster",
        y="Borrowers",
        color="Cluster",
        text_auto=".2s",
        title="Borrower Distribution Across Clusters",
    )

    st.plotly_chart(fig, use_container_width=True)