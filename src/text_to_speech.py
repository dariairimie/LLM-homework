import os
import re
import platform
import subprocess
from pathlib import Path
from openai import OpenAI

def _safe_filename(name: str) -> str:
    return re.sub(r'[\\/*?:"<>|]+', "_", name)

def tts_to_file(
    text: str,
    filepath: str = "output/recommendation.mp3",
    voice: str = "alloy",
    model: str = "gpt-4o-mini-tts",
) -> str:
    """
    Generate speech from text using OpenAI TTS and save it as an MP3 file.
    Note: Do NOT pass 'format' – recent SDKs default correctly for streaming.
    """
    client = OpenAI()
    out_path = Path(filepath)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with client.audio.speech.with_streaming_response.create(
        model=model,
        voice=voice,
        input=text,
    ) as response:
        response.stream_to_file(out_path)

    return str(out_path)

def play_audio(filepath: str) -> None:
    """Open the audio file with the OS default player."""
    system = platform.system()
    try:
        if system == "Windows":
            os.startfile(filepath)  
        elif system == "Darwin":
            subprocess.run(["open", filepath], check=False)
        else:
            subprocess.run(["xdg-open", filepath], check=False)
    except Exception:
        pass