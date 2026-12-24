import pandas as pd
import streamlit as st


def render_algorithm_comparison(comparison: pd.DataFrame) -> None:
    st.header("5. Clustering Algorithm Comparison")

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True,
    )