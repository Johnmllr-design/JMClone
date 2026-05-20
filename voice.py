import os
from TTS.api import TTS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

def speak(text, file_path=None):
    if file_path is None:
        file_path = os.path.join(BASE_DIR, "response.wav")
    tts.tts_to_file(
        text=text,
        speaker_wav=os.path.join(BASE_DIR, "speaker.wav"),
        language="en",
        file_path=file_path,
    )
