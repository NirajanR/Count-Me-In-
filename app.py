import streamlit as st

st.set_page_config(page_title="Count Me In", page_icon="🎯", layout="wide")

home = st.Page("home.py", title="Home", icon="🏠", default=True)
analyzer = st.Page("analyzer.py", title="Analyzer", icon="🎯")

pg = st.navigation([home, analyzer], position="top")
pg.run()