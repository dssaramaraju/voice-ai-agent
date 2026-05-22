import json


APPOINTMENTS_FILE = "appointments.json"


# =========================
# DOCTOR SCHEDULES
# =========================

doctor_schedule = {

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
# LOAD APPOINTMENTS
# =========================

def load_appointments():

    try:

        with open(
            APPOINTMENTS_FILE,
            "r"
        ) as file:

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


appointments = load_appointments()