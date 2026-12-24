import pandas as pd
import streamlit as st


def render_segment_summary(segments: pd.DataFrame) -> None:
    st.header("4. Business Segment Summary")

    st.dataframe(
        segments,
        use_container_width=True,
        hide_index=True,
    )