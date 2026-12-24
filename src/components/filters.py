import streamlit as st
import pandas as pd


def render_cluster_filter(
    loans: pd.DataFrame,
    cluster_column: str = "kmeans_k5",
) -> pd.DataFrame:
    st.sidebar.title("Dashboard Filters")

    clusters = sorted(loans[cluster_column].dropna().unique().tolist())

    selected_clusters = st.sidebar.multiselect(
        "Select Credit Clusters",
        options=clusters,
        default=clusters,
    )

    return loans[loans[cluster_column].isin(selected_clusters)].copy()