import streamlit as st
import requests

SERVER_URL = "http://127.0.0.1:8000"

st.title("Add Prescription")

payload = {
    "appointment_id": st.number_input("Appointment ID", 1),
    "doctor_id": st.number_input("Doctor ID", 1),
    "patient_id": st.number_input("Patient ID", 1),
    "medicines": st.text_area("Medicines"),
    "dosage": st.text_area("Dosage"),
    "instructions": st.text_area("Instructions")
}

if st.button("Save Prescription"):

    response = requests.post(
        f"{SERVER_URL}/add_prescription",
        json=payload
    )

    st.json(response.json())