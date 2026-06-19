import streamlit as st
import requests

server_url = "http://127.0.0.1:8000"

st.title("🏥 Patient Dashboard")

menu = st.sidebar.radio(
    "Patient Menu",
    [
        "Book Appointment",
        "View Prescriptions",
        "View Medical Records"
    ]
)

if menu == "Book Appointment":

    st.subheader("📅 Book Appointment")

    doctor_id = st.number_input("Doctor ID", min_value=1)
    appointment_date = st.text_input("Appointment Date")

    if st.button("Book Appointment"):

        payload = {
            "doctor_id": doctor_id,
            "appointment_date": appointment_date
        }

        response = requests.post(
            f"{server_url}/appointments",
            json=payload
        )

        if response.status_code == 200:
            st.success("Appointment booked successfully")
            st.json(response.json())
        else:
            st.error(response.text)

elif menu == "View Prescriptions":

    st.subheader("💊 View Prescriptions")

    response = requests.get(
        f"{server_url}/prescriptions"
    )

    if response.status_code == 200:
        st.json(response.json())
    else:
        st.error(response.text)

elif menu == "View Medical Records":

    st.subheader("📋 View Medical Records")

    response = requests.get(
        f"{server_url}/medical-records"
    )

    if response.status_code == 200:
        st.json(response.json())
    else:
        st.error(response.text)