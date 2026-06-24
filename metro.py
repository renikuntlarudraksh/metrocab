import streamlit as st

name = st.text_input("Name")
mobile = st.text_input("Number")

stations = ["select from","LB Nagar", "Kothapet", "Mall"]
stations = ["select to","LB Nagar", "Kothapet", "Mall"]

from_station = st.selectbox("From Station", stations)
to_station = st.selectbox("To Station", stations)

tickets = st.number_input("Tickets", min_value=1)

cab_required = st.radio(
    "Do you want cab?",
    ["Yes", "No"], index=None
)
if cab_required="yes":


else:

