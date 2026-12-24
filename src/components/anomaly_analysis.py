import pandas as pd
import streamlit as st


def render_anomaly_analysis(anomalies: pd.DataFrame) -> None:
    st.header("6. Anomaly Detection")

    st.caption(
        "Isolation Forest results from the 50,000-record analysis sample. "
        "Anomalies indicate unusual feature combinations, not confirmed fraud."
    )

    st.metric(
        "Records in Anomaly Analysis",
        f"{len(anomalies):,}",
    )

    st.dataframe(
        anomalies.head(20),
        use_container_width=True,
        hide_index=True,
    )