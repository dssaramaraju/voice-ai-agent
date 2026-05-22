import sounddevice as sd
from scipy.io.wavfile import write
import soundfile as sf

sample_rate = 16000
duration = 5

print("Speak now...")

audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype='int16',
    device=7
)

sd.wait()

write("test_audio.wav", sample_rate, audio)

print("Playing recorded audio...")

data, fs = sf.read("test_audio.wav")

sd.play(data, fs)
sd.wait()