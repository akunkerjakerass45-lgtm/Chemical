from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Struktur Molekul 3D & Alat Kimia Analitik",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hilangkan padding/header bawaan Streamlit agar tampilan 3D memenuhi layar
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {height: 100vh !important; border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).parent.joinpath("molekul-3d.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=False)
