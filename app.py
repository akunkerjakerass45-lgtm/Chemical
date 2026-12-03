from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Struktur Molekul 3D & Alat Kimia Analitik",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hilangkan header, footer, dan padding bawaan Streamlit supaya tampilan penuh
st.markdown(
    """
    <style>
    #MainMenu, header, footer {visibility: hidden; height: 0;}
    [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {border: 0; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_FILE = Path(__file__).parent / "molekul-3d.html"


@st.cache_data
def muat_html() -> str:
    return HTML_FILE.read_text(encoding="utf-8")


components.html(muat_html(), height=900, scrolling=False)
