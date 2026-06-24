import streamlit as st

st.title("Login Page")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Sign In"):
    if username == "admin" and password == "123":
        st.success("Login Successful")
        st.balloons()
        st.toast("Login Successful 🎉")
    else:
        st.error("Invalid Username or Password")
        