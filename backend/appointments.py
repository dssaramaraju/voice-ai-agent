from fastapi import APIRouter
from pydantic import BaseModel

from database.appointments import appointments, doctor_schedule

router = APIRouter()


class AppointmentRequest(BaseModel):
    patient_name: str
    doctor: str
    time: str


@router.post("/book")
def book_appointment(request: AppointmentRequest):

    # Check doctor exists
    if request.doctor not in doctor_schedule:
        return {
            "status": "error",
            "message": "Doctor not available"
        }

    # Check slot exists
    if request.time not in doctor_schedule[request.doctor]:
        return {
            "status": "error",
            "message": "Requested slot unavailable"
        }

    # Conflict detection
    for appointment in appointments:
        if (
            appointment["doctor"] == request.doctor
            and appointment["time"] == request.time
        ):
            return {
                "status": "error",
                "message": "Slot already booked"
            }

    # Store appointment
    new_appointment = {
        "patient_name": request.patient_name,
        "doctor": request.doctor,
        "time": request.time
    }

    appointments.append(new_appointment)

    return {
        "status": "success",
        "message": "Appointment booked successfully",
        "appointment": new_appointment
    }


@router.get("/appointments")
def get_appointments():
    return appointments

@router.delete("/cancel")
def cancel_appointment(
    patient_name: str,
    doctor: str,
    time: str
):

    for appointment in appointments:

        if (
            appointment["patient_name"] == patient_name
            and appointment["doctor"] == doctor
            and appointment["time"] == time
        ):

            appointments.remove(appointment)

            return {
                "status": "success",
                "message": "Appointment cancelled successfully"
            }

    return {
        "status": "error",
        "message": "Appointment not found"
    }

@router.put("/reschedule")
def reschedule_appointment(
    patient_name: str,
    doctor: str,
    old_time: str,
    new_time: str
):

    # Check doctor exists
    if doctor not in doctor_schedule:
        return {
            "status": "error",
            "message": "Doctor not available"
        }

    # Check new slot exists
    if new_time not in doctor_schedule[doctor]:
        return {
            "status": "error",
            "message": "New slot unavailable"
        }

    # Check conflict
    for appointment in appointments:

        if (
            appointment["doctor"] == doctor
            and appointment["time"] == new_time
        ):

            # Suggest alternatives
            available_slots = []

            for slot in doctor_schedule[doctor]:

                slot_taken = False

                for booked in appointments:
                    if (
                        booked["doctor"] == doctor
                        and booked["time"] == slot
                    ):
                        slot_taken = True

                if not slot_taken:
                    available_slots.append(slot)

            return {
                "status": "error",
                "message": "Requested slot already booked",
                "alternative_slots": available_slots
            }

    # Reschedule
    for appointment in appointments:

        if (
            appointment["patient_name"] == patient_name
            and appointment["doctor"] == doctor
            and appointment["time"] == old_time
        ):

            appointment["time"] = new_time

            return {
                "status": "success",
                "message": "Appointment rescheduled successfully",
                "appointment": appointment
            }

    return {
        "status": "error",
        "message": "Original appointment not found"
    }