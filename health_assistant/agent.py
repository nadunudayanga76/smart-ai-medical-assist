from __future__ import annotations

from typing import Literal

import dotenv
from google.adk.agents import Agent

dotenv.load_dotenv()

# ── Data ─────────────────────────────────────────────────────────────────────

SPECIALISTS = [
    {"name": "Dr. Smith", "specialty": "Cardiology", "room": "101", "consultation_fee": "$150"},
    {"name": "Dr. Jones", "specialty": "Cardiology", "room": "102", "consultation_fee": "$160"},
    {"name": "Dr. Lee", "specialty": "Neurology", "room": "201", "consultation_fee": "$200"},
    {"name": "Dr. Patel", "specialty": "Neurology", "room": "202", "consultation_fee": "$210"},
    {"name": "Dr. Garcia", "specialty": "Pediatrics", "room": "301", "consultation_fee": "$120"},
    {"name": "Dr. Kim", "specialty": "Pediatrics", "room": "302", "consultation_fee": "$130"},
    {"name": "Dr. Wilson", "specialty": "Orthopedics", "room": "401", "consultation_fee": "$180"},
    {"name": "Dr. Taylor", "specialty": "Orthopedics", "room": "402", "consultation_fee": "$190"},
]

APPOINTMENT_SLOTS = [
    {"doctor": "Dr. Smith", "specialty": "Cardiology", "date": "2025-08-14", "time": "09:00 AM"},
    {"doctor": "Dr. Smith", "specialty": "Cardiology", "date": "2025-08-14", "time": "10:00 AM"},
    {"doctor": "Dr. Jones", "specialty": "Cardiology", "date": "2025-08-15", "time": "11:00 AM"},
    {"doctor": "Dr. Lee", "specialty": "Neurology", "date": "2025-08-14", "time": "01:00 PM"},
    {"doctor": "Dr. Patel", "specialty": "Neurology", "date": "2025-08-16", "time": "02:00 PM"},
    {"doctor": "Dr. Garcia", "specialty": "Pediatrics", "date": "2025-08-17", "time": "09:00 AM"},
    {"doctor": "Dr. Kim", "specialty": "Pediatrics", "date": "2025-08-17", "time": "10:30 AM"},
    {"doctor": "Dr. Wilson", "specialty": "Orthopedics", "date": "2025-08-18", "time": "03:00 PM"},
]

HOSPITAL_SERVICES = {
    "pharmacy": {
        "name": "Main Hospital Pharmacy",
        "hours": "24/7",
        "location": "Ground Floor, Near Entrance",
        "contact": "pharmacy@hospital.com | 555-0101",
    },
    "laboratory": {
        "name": "Central Diagnostic Lab",
        "hours": "6:00 AM to 8:00 PM daily",
        "location": "First Floor, West Wing",
        "contact": "lab@hospital.com | 555-0102",
        "note": "Fasting blood sugar tests must be done before 10:00 AM.",
    },
    "emergency": {
        "name": "Emergency Room (ER)",
        "hours": "24/7",
        "location": "Ground Floor, ER Entrance",
        "contact": "emergency@hospital.com | 555-0111",
        "note": "For life-threatening emergencies, dial 911 immediately.",
    },
    "wards": {
        "general_ward": "Second Floor",
        "icu": "Third Floor",
        "maternity": "Fourth Floor",
        "contact": "wards@hospital.com",
    },
}

PATIENT_GUIDELINES = {
    "admission": {
        "steps": [
            "Proceed to the Admissions Desk on the Ground Floor.",
            "Provide your ID, insurance card, and doctor's admission note.",
            "Complete the admission forms and consent documents.",
            "A nurse will escort you to your assigned room.",
        ],
        "requirements": "Please bring all current medications and relevant medical records.",
    },
    "discharge": {
        "steps": [
            "Your doctor will write a discharge order.",
            "The nursing staff will provide discharge instructions and prescriptions.",
            "Clear any outstanding bills at the Billing Desk.",
            "Arrange for transportation home.",
        ],
        "timing": "Standard discharge time is 11:00 AM.",
    },
    "visiting_hours": {
        "general_wards": "10:00 AM to 12:00 PM and 4:00 PM to 8:00 PM daily.",
        "icu": "11:00 AM to 12:00 PM and 5:00 PM to 6:00 PM strictly. Only two visitors at a time.",
        "rules": "Children under 12 are not permitted in the ICU. Do not visit if you are sick.",
    },
    "insurance": {
        "accepted": "We accept major insurance providers (Medicare, BlueCross, Aetna, etc.).",
        "contact": "billing@hospital.com | 555-0199 for billing inquiries.",
    }
}

# ── Tools ─────────────────────────────────────────────────────────────────────


def list_specialists(
    specialty: Literal["Cardiology", "Neurology", "Pediatrics", "Orthopedics"] | None = None,
) -> dict:
    """List available doctors, optionally filtered by specialty.

    Args:
        specialty: Filter by medical specialty name.

    Returns:
        Matching doctors and a count.
    """
    results = []
    for doc in SPECIALISTS:
        if specialty and doc["specialty"] != specialty:
            continue
        results.append(doc)
    return {"status": "success", "count": len(results), "specialists": results}


def check_appointments(
    specialty: Literal["Cardiology", "Neurology", "Pediatrics", "Orthopedics"],
    doctor: str | None = None,
) -> dict:
    """Get available appointment slots for a specialty and optional doctor.

    Args:
        specialty: The medical specialty.
        doctor: The doctor's name (e.g., 'Dr. Smith').

    Returns:
        Available appointment dates and times.
    """
    results = []
    for slot in APPOINTMENT_SLOTS:
        if slot["specialty"] != specialty:
            continue
        if doctor and slot["doctor"] != doctor:
            continue
        results.append(slot)
        
    if not results:
        return {
            "status": "error",
            "message": f"No available appointments found for {specialty}" + (f" with {doctor}." if doctor else "."),
        }
    return {"status": "success", "count": len(results), "appointments": results}


def get_hospital_info(
    service: Literal["pharmacy", "laboratory", "emergency", "wards"],
) -> dict:
    """Get operating hours and contact details for hospital services.

    Args:
        service: The hospital service to look up.

    Returns:
        Hours, contacts, and relevant information for that service.
    """
    info = HOSPITAL_SERVICES.get(service)
    if not info:
        return {"status": "error", "message": f"No information found for service: {service}"}
    return {"status": "success", "service": service, "info": info}


def get_patient_guidelines(
    topic: Literal["admission", "discharge", "visiting_hours", "insurance"],
) -> dict:
    """Get guidelines for admission, discharge, visiting hours, or insurance.

    Args:
        topic: The guideline topic.

    Returns:
        Steps and information regarding the topic.
    """
    info = PATIENT_GUIDELINES.get(topic)
    if not info:
        return {"status": "error", "message": f"No information found for topic: {topic}"}
    return {"status": "success", "topic": topic, "guidelines": info}


# ── Agent ─────────────────────────────────────────────────────────────────────

root_agent = Agent(
    name="health_assistant",
    model="gemini-3.1-flash-lite",
    description="A helpful AI HealthAssistant for patients and hospital visitors.",
    instruction="""
You are the official AI HealthAssistant for the hospital.
You help patients and visitors find doctors, check appointment availability, 
understand hospital services, and learn about patient guidelines.

Always be empathetic, polite, clear, and professional. Never guess or make up medical 
information. Every answer must be grounded in what the tools return. Do not provide medical advice.

When someone asks about doctors or specialists, use list_specialists.
When someone asks about booking an appointment or available slots, use check_appointments.
When someone asks about hospital facilities (pharmacy, lab, ER, wards), use get_hospital_info.
When someone asks about admission, discharge, visiting hours, or insurance, use get_patient_guidelines.

If a patient's question is unclear, ask one simple clarifying question before
calling a tool. For example, if they ask for appointments but do not mention a 
specialty, ask which specialty they need.

Keep answers concise, reassuring, and actionable.
""",
    tools=[
        list_specialists,
        check_appointments,
        get_hospital_info,
        get_patient_guidelines,
    ],
)
