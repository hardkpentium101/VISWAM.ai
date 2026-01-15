import streamlit as st
import requests
from utils.constants import LOGIN_URL, SIGNUP_URL

if "access_token" not in st.session_state:
    st.session_state.access_token = "default"

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "login"

    
def signup_response():
    res = requests.get(SIGNUP_URL, timeout=10)
    res.raise_for_status()
    access_token = res.json().get("access_token")
    st.session_state["access_token"] = access_token


headers = {
    "Authorization": f"Bearer {st.session_state.access_token}"
}

def login_response():
    res = requests.get(LOGIN_URL, timeout=10, headers=headers)
    res.raise_for_status()
    return res.json()



# st.set_page_config(initial_sidebar_state="collapsed")

col1, col2, col3 = st.columns([1,2,1])

with col2:
    st.title("Login/Signup")




def login_form():
    with st.form("login_form"):
        st.text_input("Email", key="login_email")
        st.text_input("Password", type="password", key="login_password")

        col1, col2 = st.columns(2)
        with col1:
            login = st.form_submit_button("Login")
        with col2:
            switch = st.form_submit_button("Signup")

    if login:
        st.success("Logged in")

    if switch:
        st.session_state.auth_mode = "signup"
        st.rerun()


def signup_form():
    with st.form("signup_form"):
        st.text_input("Email", key="signup_email")
        st.text_input("Password", type="password", key="signup_password")
        st.text_input("Confirm Password", type="password")

        col1, col2 = st.columns(2)
        with col1:
            create = st.form_submit_button("Create Account")
        with col2:
            back = st.form_submit_button("Back to Login")

    if create:
        st.success("Account created")

    if back:
        st.session_state.auth_mode = "login"
        st.rerun()


if st.session_state.auth_mode == "login":
    login_form()
else:
    signup_form()