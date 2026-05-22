def process_user_message(user_message):

    original_message = user_message

    user_message = user_message.lower()

    doctor = None

    intent = "unknown"

    patient_name = "AI User"

    time = None

    old_time = None

    new_time = None


    # =========================
    # INTENT DETECTION
    # =========================

    # BOOK

    if (

        "book" in user_message
        or "बुक" in user_message
        or "வேண்டும்" in user_message

    ):

        intent = "book_appointment"


    # CANCEL

    elif (

        "cancel" in user_message
        or "ரத்து" in user_message
        or "रद्द" in user_message
        or "रद" in user_message

    ):

        intent = "cancel_appointment"


    # RESCHEDULE

    elif (

        "reschedule" in user_message
        or "change" in user_message
        or "move" in user_message
        or "மாற்ற" in user_message
        or "बदल" in user_message

    ):

        intent = "reschedule_appointment"


    # =========================
    # PATIENT NAME EXTRACTION
    # =========================

    words = original_message.split()

    if "for" in user_message:

        try:

            for_index = words.index("for")

            patient_name = words[
                for_index + 1
            ]

        except:

            patient_name = "AI User"


    # =========================
    # DOCTOR DETECTION
    # =========================

    # CARDIOLOGIST

    if (

        "cardiologist" in user_message
        or "cardiology" in user_message
        or "cardio" in user_message
        or "heart doctor" in user_message
        or "कार्डियोलॉजिस्ट" in user_message
        or "கார்டியாலஜிஸ்ட்" in user_message

    ):

        doctor = "cardiologist"


    # DERMATOLOGIST

    elif (

        "dermatologist" in user_message
        or "dermatology" in user_message
        or "skin doctor" in user_message
        or "डर्मेटोलॉजिस्ट" in user_message
        or "டெர்மடாலஜிஸ்ட்" in user_message

    ):

        doctor = "dermatologist"


    # =========================
    # TIME EXTRACTION
    # =========================

    times_found = []


    if "10" in user_message:

        times_found.append(
            "10:00 AM"
        )

    if "11" in user_message:

        times_found.append(
            "11:00 AM"
        )

    if "1" in user_message:

        times_found.append(
            "1:00 PM"
        )

    if "2" in user_message:

        times_found.append(
            "2:00 PM"
        )

    if "3" in user_message:

        times_found.append(
            "3:00 PM"
        )

    if "4" in user_message:

        times_found.append(
            "4:00 PM"
        )

    if "5" in user_message:

        times_found.append(
            "5:00 PM"
        )


    # =========================
    # RESCHEDULE FLOW
    # =========================

    if intent == "reschedule_appointment":

        if len(times_found) >= 2:

            old_time = times_found[0]

            new_time = times_found[1]

        return {

            "intent": intent,

            "patient_name": patient_name,

            "doctor": doctor,

            "old_time": old_time,

            "new_time": new_time
        }


    # =========================
    # BOOK/CANCEL FLOW
    # =========================

    if len(times_found) > 0:

        time = times_found[-1]


    return {

        "intent": intent,

        "patient_name": patient_name,

        "doctor": doctor,

        "time": time
    }