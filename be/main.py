from fastapi import FastAPI, HTTPException
from databases import supabase_c

app = FastAPI()


# ==================================================
# REGISTER
# ==================================================

@app.post("/register")
def register(payload: dict):

    try:

        existing_user = (
            supabase_c
            .table("users")
            .select("*")
            .eq("email", payload["email"])
            .execute()
        )

        if existing_user.data:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

        user = (
            supabase_c
            .table("users")
            .insert({
                "full_name": payload["full_name"],
                "email": payload["email"],
                "password": payload["password"],
                "role": payload["role"],
                "phone": payload["phone"],
                "gender": payload["gender"]
            })
            .execute()
        )

        if not user.data:
            raise HTTPException(
                status_code=400,
                detail="User creation failed"
            )

        user_id = user.data[0]["id"]

        # ---------------- DOCTOR ----------------

        if payload["role"] == "doctor":

            supabase_c.table("doctors").insert({

                "user_id": user_id,
                "specialization": payload.get("specialization"),
                "qualification": payload.get("qualification"),
                "experience_years": payload.get("experience_years"),
                "hospital_name": payload.get("hospital_name"),
                "consultation_fee": payload.get("consultation_fee"),
                "available_days": payload.get("available_days"),
                "available_time": payload.get("available_time"),

            }).execute()

        # ---------------- PATIENT ----------------

        elif payload["role"] == "patient":

            supabase_c.table("patients").insert({

                "user_id": user_id,
                "age": payload.get("age"),
                "blood_group": payload.get("blood_group"),
                "height": payload.get("height"),
                "weight": payload.get("weight"),
                "allergies": payload.get("allergies"),
                "medical_history": payload.get("medical_history"),
                "emergency_contact": payload.get("emergency_contact"),
                "address": payload.get("address")

            }).execute()

        return {
            "success": True,
            "message": "Registration Successful",
            "user_id": user_id
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==================================================
# LOGIN
# ==================================================

@app.post("/login")
def login(payload: dict):

    try:

        email = payload["email"]
        password = payload["password"]

        user = (
            supabase_c
            .table("users")
            .select("*")
            .eq("email", email)
            .eq("password", password)
            .execute()
        )

        if not user.data:
            raise HTTPException(
                status_code=401,
                detail="Invalid Email or Password"
            )

        return {
            "success": True,
            "message": "Login Successful",
            "user": user.data[0]
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==================================================
# BOOK APPOINTMENT
# ==================================================

@app.post("/book_appointment")
def book_appointment(payload: dict):

    try:

        appointment = (
            supabase_c
            .table("appointments")
            .insert({
                "doctor_id": payload["doctor_id"],
                "patient_id": payload["patient_id"],
                "appointment_date": payload["appointment_date"],
                "appointment_time": payload["appointment_time"],
                "symptoms": payload["symptoms"],
                "notes": payload["notes"]
            })
            .execute()
        )

        return {
            "success": True,
            "message": "Appointment Booked",
            "data": appointment.data
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==================================================
# ADD PRESCRIPTION
# ==================================================

@app.post("/add_prescription")
def add_prescription(payload: dict):

    appointment = (
        supabase_c
        .table("appointments")
        .select("*")
        .eq("appointment_id", payload["appointment_id"])
        .execute()
    )

    if not appointment.data:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    prescription = (
        supabase_c
        .table("prescriptions")
        .insert({
            "appointment_id": payload["appointment_id"],
            "doctor_id": payload["doctor_id"],
            "patient_id": payload["patient_id"],
            "medicines": payload["medicines"],
            "dosage": payload["dosage"],
            "instructions": payload["instructions"]
        })
        .execute()
    )

    return {
        "success": True,
        "data": prescription.data
    }

# ==================================================
# GET DOCTORS
# ==================================================

@app.get("/doctors")
def get_doctors():

    doctors = (
        supabase_c
        .table("doctors")
        .select("*")
        .execute()
    )

    return doctors.data


# ==================================================
# GET PATIENTS
# ==================================================

@app.get("/patients")
def get_patients():

    patients = (
        supabase_c
        .table("patients")
        .select("*")
        .execute()
    )

    return patients.data


# ==================================================
# ROOT
# ==================================================

@app.get("/")
def home():

    return {
        "message": "Hospital Management API Running"
    }