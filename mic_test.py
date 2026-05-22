import speech_recognition as sr

mic_list = sr.Microphone.list_microphone_names()

for index, mic_name in enumerate(mic_list):
    print(f"{index}: {mic_name}")