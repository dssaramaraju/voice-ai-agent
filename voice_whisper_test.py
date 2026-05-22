from voice.voice_input import (
    record_voice,
    convert_speech_to_text
)

audio_file = record_voice()

text = convert_speech_to_text(audio_file)

print("Recognized Text:")
print(text)