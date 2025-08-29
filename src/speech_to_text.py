import sounddevice as sd
import numpy as np
import wave
import keyboard
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(dotenv_path="config.env", override=True)
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY is missing in config.env")

client = OpenAI(api_key=api_key)

def record_until_key(key="space", samplerate=16000, path="input.wav"):
    print(f"Hold {key} to record, release to stop...")

    keyboard.wait(key, suppress=False)
    print("Recording...")

    recording = []
    stream = sd.InputStream(samplerate=samplerate, channels=1, dtype='int16')
    stream.start()

    while keyboard.is_pressed(key):
        data, _ = stream.read(1024)
        recording.append(data)

    stream.stop()
    stream.close()

    print("Stopped recording.")

    audio = np.concatenate(recording, axis=0)


    with wave.open(path, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)  
        wf.setframerate(samplerate)
        wf.writeframes(audio.tobytes())

    return path

def transcribe(path):
    with open(path, "rb") as f:
        transcript = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=f
        )
    return transcript.text

def get_voice_input():
    wav_path = record_until_key("space")
    return transcribe(wav_path)