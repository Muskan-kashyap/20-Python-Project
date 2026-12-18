import numpy as np
import pyttsx3
import speech_recognition as sr
import sounddevice as sd
from sympy import re

def get(duration=5, sample_rate=16000):
    r = sr.Recognizer()

    print("Listening...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels = 1,
        dtype="int16",
    )

    sd.wait()
    print("Done...")

    audio = sr.AudioData(recording.tobytes(), sample_rate, 2)

    try:
        text = r.recognize_google(audio)
        print("You said: " + text)
        return text
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand audio")
        return None
    except sr.RequestError as e:
        print(f"Network error: {e}")
        return None

get()
    