import streamlit as st
st.title("Student Registration")
name = st.text_input("Full Name")
email = st.text_input("Email")
mobile = st.text_input("Phone Number")
course = st.selectbox("Select Course", ["Python", "Java"])
if st.button("Register"):
    if not name or not email or not mobile:
        st.warning("please fill all details")
        st.balloons()
    else:
        st.success("Registration Successful")