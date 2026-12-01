from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Pulse Run",
    page_icon="⚡",
    layout="wide",
)

st.markdown(
    """
    <style>
    #MainMenu, footer, header { visibility: hidden; }
    [data-testid="stAppViewContainer"] { background: #090b18; }
    [data-testid="stMainBlockContainer"] {
        max-width: none;
        padding: 0;
    }
    iframe {
        border: none;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

page = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
components.html(page, height=900, scrolling=False)
