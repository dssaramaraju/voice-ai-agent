import json
import os


APPOINTMENTS_FILE = "appointments.json"


# =========================
# LOAD APPOINTMENTS
# =========================

def load_appointments():

    if not os.path.exists(
        APPOINTMENTS_FILE
    ):

        return []

    with open(
        APPOINTMENTS_FILE,
        "r"
    ) as file:

        try:

            return json.load(file)

        except:

            return []


# =========================
# SAVE APPOINTMENTS
# =========================

def save_appointments(
    appointments
):

    with open(
        APPOINTMENTS_FILE,
        "w"
    ) as file:

        json.dump(
            appointments,
            file,
            indent=4
        )


# =========================
# NORMALIZE TIME
# =========================

def normalize_time(time_value):

    if not time_value:

        return ""

    return (

        time_value
        .replace(".", "")
        .replace(" ", "")
        .lower()
    )


# =========================
# NORMALIZE TEXT
# =========================

def normalize_text(text):

    if not text:

        return ""

    return (

        text
        .strip()
        .lower()
    )


# =========================
# DOCTOR SLOT CONFIG
# =========================

doctor_slots = {

    "cardiologist": [

        "10:00 AM",

        "11:00 AM",

        "2:00 PM",

        "4:00 PM"
    ],

    "dermatologist": [

        "9:00 AM",

        "1:00 PM",

        "3:00 PM",

        "5:00 PM"
    ]
}


# =========================
# MAIN EXECUTOR
# =========================

def execute_agent_action(
    ai_result
):

    intent = ai_result.get(
        "intent"
    )

    doctor = normalize_text(
        ai_result.get("doctor")
    )

    patient_name = ai_result.get(
        "patient_name",
        "AI User"
    )

    time = ai_result.get(
        "time"
    )

    appointments = (
        load_appointments()
    )


    # =========================
    # BOOK APPOINTMENT
    # =========================

    if intent == "book_appointment":

        # Doctor validation
        if doctor not in doctor_slots:

            return {

                "status": "error",

                "message":
                "Doctor not available"
            }

        # Time validation
        valid_slots = [

            normalize_time(slot)

            for slot in doctor_slots[
                doctor
            ]
        ]

        if normalize_time(time) not in valid_slots:

            return {

                "status": "error",

                "message":
                "Requested slot unavailable",

                "available_slots":
                doctor_slots[doctor]
            }

        # Conflict check
        for appointment in appointments:

            if (

                normalize_text(
                    appointment["doctor"]
                )
                == doctor

                and

                normalize_time(
                    appointment["time"]
                )
                == normalize_time(time)

            ):

                return {

                    "status": "error",

                    "message":
                    "Slot already booked"
                }

        # Save appointment
        new_appointment = {

            "patient_name":
            patient_name,

            "doctor":
            doctor,

            "time":
            time
        }

        appointments.append(
            new_appointment
        )

        save_appointments(
            appointments
        )

        return {

            "status": "success",

            "message":
            "Appointment booked successfully",

            "appointment":
            new_appointment
        }


    # =========================
    # CANCEL APPOINTMENT
    # =========================

    elif intent == "cancel_appointment":

        updated_appointments = []

        removed = False

        for appointment in appointments:

            if (

                normalize_text(
                    appointment["doctor"]
                )
                == doctor

                and

                normalize_time(
                    appointment["time"]
                )
                == normalize_time(time)

            ):

                removed = True

            else:

                updated_appointments.append(
                    appointment
                )

        save_appointments(
            updated_appointments
        )

        if removed:

            return {

                "status": "success",

                "message":
                "Appointment cancelled successfully"
            }

        return {

            "status": "error",

            "message":
            "Appointment not found"
        }


    # =========================
    # RESCHEDULE APPOINTMENT
    # =========================

    elif (
        intent
        == "reschedule_appointment"
    ):

        old_time = ai_result.get(
            "old_time"
        )

        new_time = ai_result.get(
            "new_time"
        )

        found = False

        # Check valid slot
        valid_slots = [

            normalize_time(slot)

            for slot in doctor_slots[
                doctor
            ]
        ]

        if (

            normalize_time(new_time)
            not in valid_slots

        ):

            return {

                "status": "error",

                "message":
                "Requested new slot unavailable"
            }

        # Find original appointment
        for appointment in appointments:

            if (

                normalize_text(
                    appointment["doctor"]
                )
                == doctor

                and

                normalize_time(
                    appointment["time"]
                )
                == normalize_time(
                    old_time
                )

            ):

                found = True

                # Conflict check
                for existing in appointments:

                    if (

                        normalize_text(
                            existing["doctor"]
                        )
                        == doctor

                        and

                        normalize_time(
                            existing["time"]
                        )
                        == normalize_time(
                            new_time
                        )

                    ):

                        return {

                            "status": "error",

                            "message":
                            "New slot already booked"
                        }

                # Update slot
                appointment["time"] = (
                    new_time
                )

                save_appointments(
                    appointments
                )

                return {

                    "status": "success",

                    "message":
                    "Appointment rescheduled successfully"
                }

        if not found:

            return {

                "status": "error",

                "message":
                "Original appointment not found"
            }


    # =========================
    # UNKNOWN INTENT
    # =========================

    return {

        "status": "error",

        "message":
        "Unknown intent"
    }