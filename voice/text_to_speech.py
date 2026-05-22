from gtts import gTTS
from playsound import playsound

import uuid
import os


def speak_text(text, language="en"):

    # Unique file every time
    audio_file = f"response_{uuid.uuid4()}.mp3"

    tts = gTTS(
        text=text,
        lang=language
    )

    tts.save(audio_file)

    print("\nAI Voice Response Playing...\n")

    playsound(audio_file)

    # Delete file after playing
    if os.path.exists(audio_file):

        os.remove(audio_file)