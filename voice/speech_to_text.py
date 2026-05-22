import speech_recognition as sr


recognizer = sr.Recognizer()


def convert_speech_to_text(
    audio_file,
    language="en"
):

    try:

        with sr.AudioFile(audio_file) as source:

            audio_data = recognizer.record(
                source
            )

        # Language mapping
        language_mapping = {
            "en": "en-IN",
            "hi": "hi-IN",
            "ta": "ta-IN"
        }

        selected_language = (
            language_mapping.get(
                language,
                "en-IN"
            )
        )

        text = recognizer.recognize_google(
            audio_data,
            language=selected_language
        )

        return text

    except Exception as error:

        print("\nSpeech Recognition Error:")
        print(error)

        return ""