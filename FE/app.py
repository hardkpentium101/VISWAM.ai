import streamlit as st

st.set_page_config("Viswam.ai")


col1, col2, col3 = st.columns([1,1,1])
with col2:
    st.header("VISWAM.Ai")
tab1, tab2, tab3 = st.tabs(["Overview", "Analytics", "Settings"])