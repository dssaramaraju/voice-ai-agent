import streamlit as st
import requests
import json

from voice.voice_input import (
    record_voice
)

from voice.speech_to_text import (
    convert_speech_to_text
)

from services.language_detection import (
    detect_language
)

from voice.text_to_speech import (
    speak_text
)


# =========================
# PAGE CONFIG
# =========================

st.set_page_config(

    page_title=
    "Voice AI Appointment Agent",

    page_icon="🎤",

    layout="wide"
)


# =========================
# SIDEBAR
# =========================

st.sidebar.title(
    "🤖 AI Healthcare Agent"
)

st.sidebar.success(
    "System Active"
)

st.sidebar.markdown("---")

st.sidebar.subheader(
    "✨ Features"
)

st.sidebar.write(
    "✅ Voice Appointment Booking"
)

st.sidebar.write(
    "✅ Appointment Cancellation"
)

st.sidebar.write(
    "✅ Multilingual Support"
)

st.sidebar.write(
    "✅ AI Voice Responses"
)

st.sidebar.write(
    "✅ Appointment History"
)

st.sidebar.markdown("---")

st.sidebar.info(

    "Supported Languages:\n\n"

    "• English\n"

    "• Hindi\n"

    "• Tamil"
)


# =========================
# HEADER
# =========================

st.markdown(
    """
    <h1 style='text-align:center;'>
    🎤 Voice AI Appointment Agent
    </h1>
    """,

    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='text-align:center; font-size:18px;'>
    Book and cancel doctor appointments using voice commands.
    </p>
    """,

    unsafe_allow_html=True
)

st.markdown("---")


# =========================
# LOAD APPOINTMENTS
# =========================

try:

    with open(
        "appointments.json",
        "r"
    ) as file:

        appointments = json.load(file)

except:

    appointments = []


# =========================
# METRICS
# =========================

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "📅 Total Appointments",
        len(appointments)
    )

with col2:

    st.metric(
        "👨‍⚕ Available Doctors",
        2
    )

with col3:

    st.metric(
        "🌍 Supported Languages",
        3
    )

st.markdown("---")


# =========================
# TABS
# =========================

tab1, tab2 = st.tabs([

    "🎙 Voice Assistant",

    "📅 Scheduled Appointments"
])


# =========================
# TAB 1
# =========================

with tab1:

    st.subheader(
        "🎤 Start Voice Interaction"
    )

    st.write(
        "Click below and speak your request."
    )

    # =========================
    # LANGUAGE SELECTION
    # =========================

    selected_language = st.selectbox(

        "🌍 Select Speaking Language",

        [
            "English",
            "Hindi",
            "Tamil"
        ]
    )

    language_codes = {

        "English": "en",

        "Hindi": "hi",

        "Tamil": "ta"
    }

    language_code = (
        language_codes[
            selected_language
        ]
    )

    # =========================
    # START BUTTON
    # =========================

    if st.button(
        "🎙 Start Voice Assistant"
    ):

        with st.spinner(
            "AI is listening..."
        ):

            # =========================
            # RECORD AUDIO
            # =========================

            audio_file = (
                record_voice()
            )

            # =========================
            # SPEECH TO TEXT
            # =========================

            user_text = (
                convert_speech_to_text(
                    audio_file,
                    language=language_code
                )
            )

            # =========================
            # SHOW TEXT
            # =========================

            st.subheader(
                "📝 Recognized Text"
            )

            st.info(user_text)

            # =========================
            # DETECT LANGUAGE
            # =========================

            detected_language = (
                detect_language(
                    user_text
                )
            )

            language_names = {

                "en": "English",

                "hi": "Hindi",

                "ta": "Tamil"
            }

            display_language = (
                language_names.get(
                    detected_language,
                    "English"
                )
            )

            st.subheader(
                "🌍 Detected Language"
            )

            st.success(
                display_language
            )

            # =========================
            # SEND TO BACKEND
            # =========================

            response = requests.post(

                "http://127.0.0.1:8000/ai",

                params={
                    "user_message":
                    user_text
                }
            )

            result = response.json()

            # =========================
            # SHOW AI RESPONSE
            # =========================

            st.subheader(
                "🤖 AI Response"
            )

            st.json(result)

            # =========================
            # RESPONSE MESSAGE
            # =========================

            execution_result = (
                result.get(
                    "execution_result",
                    {}
                )
            )

            message = (
                execution_result.get(
                    "message",
                    "Task completed"
                )
            )

            st.success(message)

            # =========================
            # TEXT TO SPEECH
            # =========================

            speak_text(
                message,
                detected_language
            )


# =========================
# TAB 2
# =========================

with tab2:

    st.subheader(
        "📅 Scheduled Appointments"
    )

    try:

        with open(
            "appointments.json",
            "r"
        ) as file:

            appointments = json.load(file)

        if appointments:

            st.dataframe(
                appointments,
                use_container_width=True
            )

        else:

            st.warning(
                "No appointments scheduled"
            )

    except Exception as error:

        st.error(
            f"Unable to load appointments: {error}"
        )


# =========================
# FOOTER
# =========================

st.markdown("---")

st.caption(
    "Voice AI Healthcare Assistant • FastAPI + Streamlit"
)