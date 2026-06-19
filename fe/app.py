import streamlit as st
import requests

SERVER_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Hospital Management System",
    layout="wide"
)

st.title("🏥 Hospital Management System")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Doctor Register",
    "Patient Register",
    "Login",
    "Book Appointment",
    "Add Prescription"
])


# DOCTOR_REGISTRATION


with tab1:

    st.header("👨‍⚕️ Doctor Registration")

    doctor_payload = {
        "full_name": st.text_input("Full Name", key="d_name"),
        "email": st.text_input("Email", key="d_email"),
        "password": st.text_input("Password", type="password", key="d_pass"),
        "role": "doctor",
        "phone": st.text_input("Phone", key="d_phone"),
        "gender": st.selectbox(
            "Gender",
            ["Male", "Female"],
            key="d_gender"
        ),

        "specialization": st.text_input("Specialization"),
        "qualification": st.text_input("Qualification"),
        "experience_years": st.number_input(
            "Experience Years",
            min_value=0
        ),
        "hospital_name": st.text_input("Hospital Name"),
        "consultation_fee": st.number_input(
            "Consultation Fee",
            min_value=0
        ),
        "available_days": st.text_input("Available Days"),
        "available_time": st.text_input("Available Time"),
    }

    if st.button("Register Doctor"):

        response = requests.post(
            f"{SERVER_URL}/register",
            json=doctor_payload
        )

        st.json(response.json())


# PATIENT_REGISTRATION


with tab2:

    st.header("🧑 Patient Registration")

    patient_payload = {
        "full_name": st.text_input("Full Name", key="p_name"),
        "email": st.text_input("Email", key="p_email"),
        "password": st.text_input("Password", type="password", key="p_pass"),
        "role": "patient",
        "phone": st.text_input("Phone", key="p_phone"),
        "gender": st.selectbox(
            "Gender",
            ["Male", "Female"],
            key="p_gender"
        ),

        "age": st.number_input(
            "Age",
            min_value=1
        ),
        "blood_group": st.text_input("Blood Group"),
        "height": st.number_input("Height"),
        "weight": st.number_input("Weight"),
        "allergies": st.text_area("Allergies"),
        "medical_history": st.text_area("Medical History"),
        "emergency_contact": st.text_input("Emergency Contact"),
        "address": st.text_area("Address", key="patient_address")
    }

    if st.button("Register Patient"):

        response = requests.post(
            f"{SERVER_URL}/register",
            json=patient_payload
        )

        st.json(response.json())


# LOGIN_page


with tab3:

    st.header("🔐 Login")

    email = st.text_input("Email", key="login_email")

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button("Login"):

        response = requests.post(
            f"{SERVER_URL}/login",
            json={
                "email": email,
                "password": password
            }
        )

        st.json(response.json())


# BOOK_APPOINTMENT


with tab4:

    st.header("📅 Book Appointment")

    appointment_payload = {

        "doctor_id": st.number_input(
            "Doctor ID",
            min_value=1
        ),

        "patient_id": st.number_input(
            "Patient ID",
            min_value=1
        ),

        "appointment_date": str(
            st.date_input("Appointment Date")
        ),

        "appointment_time": st.text_input(
            "Appointment Time"
        ),

        "symptoms": st.text_area(
            "Symptoms"
        ),

        "notes": st.text_area(
            "Notes"
        )
    }

    if st.button("Book Appointment"):

        response = requests.post(
            f"{SERVER_URL}/book_appointment",
            json=appointment_payload
        )

        st.json(response.json())


# Add-PRESCRIPTION

with tab5:

    st.header("💊 Add Prescription")

    try:
        response = requests.get(f"{SERVER_URL}/appointments")
        appointments = response.json()

        # If API returns {"data": [...]}
        if isinstance(appointments, dict) and "data" in appointments:
            appointments = appointments["data"]

    except Exception as e:
        st.error(f"Error fetching appointments: {e}")
        appointments = []

    if not isinstance(appointments, list) or len(appointments) == 0:
        st.warning("No appointments found. Book an appointment first.")
        st.stop()

    # Safe format function
    def format_appointment(x):
        return (
            f"Appointment {x.get('appointment_id', 'N/A')} | "
            f"Doctor {x.get('doctor_id', 'N/A')} | "
            f"Patient {x.get('patient_id', 'N/A')}"
        )

    selected = st.selectbox(
        "Select Appointment",
        appointments,
        format_func=format_appointment
    )

    # Safely extract values
    appointment_id = selected.get("appointment_id")
    doctor_id = selected.get("doctor_id")
    patient_id = selected.get("patient_id")

    st.write("Doctor ID:", doctor_id)
    st.write("Patient ID:", patient_id)

    medicines = st.text_area("Medicines")
    dosage = st.text_area("Dosage")
    instructions = st.text_area("Instructions")

    if st.button("Save Prescription"):

        payload = {
            "appointment_id": appointment_id,
            "doctor_id": doctor_id,
            "patient_id": patient_id,
            "medicines": medicines,
            "dosage": dosage,
            "instructions": instructions
        }

        try:
            response = requests.post(
                f"{SERVER_URL}/add_prescription",
                json=payload
            )

            st.json(response.json())

        except Exception as e:
            st.error(f"Failed to save prescription: {e}")