from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Butane Soft Sensor",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

HTML_FILE = Path(__file__).parent / "index.html"

if not HTML_FILE.exists():
    st.error("index.html file nahi mili. Please app.py ke sath index.html bhi upload karein.")
    st.stop()

html_content = HTML_FILE.read_text(encoding="utf-8")

# Original website is rendered as-is inside Streamlit.
# Its HTML, CSS, JavaScript and embedded model data are not rewritten.
components.html(
    html_content,
    height=1200,
    scrolling=True,
)
