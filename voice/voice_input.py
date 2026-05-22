import sounddevice as sd
from scipy.io.wavfile import write

from groq import Groq
import os

from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def record_voice():

    sample_rate = 16000
    duration = 8

    print("Recording started... Speak now")

    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype='int16'
    )

    sd.wait()

    print("Recording completed")

    write("recorded_audio.wav", sample_rate, audio)

    return "recorded_audio.wav"


def convert_speech_to_text(audio_file):

    with open(audio_file, "rb") as file:

        transcription = client.audio.transcriptions.create(
            file=file,
            model="whisper-large-v3",
            language="en"
        )

    return transcription.text