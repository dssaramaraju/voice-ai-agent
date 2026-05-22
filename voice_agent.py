import requests

from voice.voice_input import (
    record_voice,
    convert_speech_to_text
)

from voice.text_to_speech import speak_text

from services.language_detection import (
    detect_language
)


def run_voice_ai_agent():

    print("\nVOICE AI AGENT STARTED\n")

    # STEP 1 → Record voice
    audio_file = record_voice()

    # STEP 2 → Speech to text
    user_text = convert_speech_to_text(audio_file)

    print("\nRecognized Text:")
    print(user_text)

    # =========================
    # LANGUAGE DETECTION
    # =========================

    language = detect_language(user_text)

    # Force English for short inputs
    if len(user_text.split()) <= 2:

        language = "en"

    print("\nDetected Language:")
    print(language)

    # =========================
    # SEND TO BACKEND
    # =========================

    response = requests.post(
        "http://127.0.0.1:8000/ai",
        params={
            "user_message": user_text
        }
    )

    result = response.json()

    print("\nFINAL RESULT:")
    print(result)

    # =========================
    # HANDLE MEMORY RESPONSES
    # =========================

    if "message" in result:

        message = result["message"]

    else:

        execution_result = result.get(
            "execution_result",
            {}
        )

        message = execution_result.get(
            "message",
            "Task completed"
        )

    # =========================
    # SPEAK RESPONSE
    # =========================

    speak_text(message, language)


run_voice_ai_agent()