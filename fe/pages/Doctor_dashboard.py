import streamlit as st

st.title("Doctor Dashboard")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "View Appointments",
        "Add Prescription"
    ]
)

if menu == "View Appointments":
    st.header("Appointments")

elif menu == "Add Prescription":
    st.header("Add Prescription")