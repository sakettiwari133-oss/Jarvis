import speech_recognition as sr
import sys

r = sr.Recognizer()
try:
    with sr.Microphone() as source:
        print("Adjusting for ambient noise (1s)...")
        r.adjust_for_ambient_noise(source, duration=1)
        print("Please speak now (listening up to 8s)...")
        audio = r.listen(source, timeout=5, phrase_time_limit=8)
except Exception as e:
    print("Microphone error:", e)
    sys.exit(1)

try:
    print("Recognizing...")
    text = r.recognize_google(audio)
    print("You said:", text)
except sr.UnknownValueError:
    print("Could not understand audio")
except sr.RequestError as e:
    print("Request error:", e)
except Exception as e:
    print("Error:", e)

sys.exit(0)
