import streamlit as st

st.set_page_config(page_title="Interview Universe", page_icon="🌌", layout="wide")
portfolio = st.Page("walkthrough.py", title="Portfolio walkthrough", icon="🌌", default=True)
live = st.Page("stage5_public.py", title="Live AI (your own key)", icon="🎙️")
st.navigation([portfolio, live]).run()
