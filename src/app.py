from pathlib import Path

import pandas as pd
import streamlit as st

from components.header import render_header
from components.filters import render_cluster_filter
from components.metrics import render_metrics
from components.cluster_distribution import render_cluster_distribution
from components.default_analysis import render_default_analysis
from components.financial_profile import render_financial_profile
from components.segment_summary import render_segment_summary
from components.algorithm_comparison import render_algorithm_comparison
from components.anomaly_analysis import render_anomaly_analysis


# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Credfolio | Credit Portfolio Analytics",
    page_icon="📊",
    layout="wide",
)


# --------------------------------------------------
# Data loading
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "cleaned"


@st.cache_data
def load_data():
    loans = pd.read_csv(DATA_DIR / "loans_with_kmeans_clusters.csv")
    segments = pd.read_csv(DATA_DIR / "business_segment_summary.csv")
    comparison = pd.read_csv(DATA_DIR / "clustering_algorithm_comparison.csv")
    anomalies = pd.read_csv(DATA_DIR / "anomaly_detection_results.csv")

    return loans, segments, comparison, anomalies


try:
    loans, segments, comparison, anomalies = load_data()
except Exception as error:
    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# --------------------------------------------------
# Dashboard rendering
# --------------------------------------------------
render_header()

filtered_loans = render_cluster_filter(loans)

if filtered_loans.empty:
    st.warning("Please select at least one cluster.")
    st.stop()

render_metrics(filtered_loans)

st.divider()
render_cluster_distribution(filtered_loans)

st.divider()
render_default_analysis(filtered_loans)

st.divider()
render_financial_profile(filtered_loans)

st.divider()
render_segment_summary(segments)

st.divider()
render_algorithm_comparison(comparison)

st.divider()
render_anomaly_analysis(anomalies)


# --------------------------------------------------
# Footer
# --------------------------------------------------
st.divider()

st.caption(
    "Credfolio | Academic Credit Portfolio Analytics Project | "
    "Historical analysis only — not a lending or underwriting recommendation."
)