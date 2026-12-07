import speech_recognition as sr

from .config import LANGUAGE


def listen_once() -> str:
    """Record from the mic until the person stops talking, return the text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source, phrase_time_limit=8)
    try:
        return r.recognize_google(audio, language=LANGUAGE)
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        print(f"speech service problem: {e}")
        return ""
