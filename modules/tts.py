import os
import uuid
from pathlib import Path
from gtts import gTTS

from modules.config import settings


def synthesize_text_to_speech(text: str) -> str:
    output_folder = Path(__file__).resolve().parent.parent / "static"
    output_folder.mkdir(parents=True, exist_ok=True)
    filename = f"response_{uuid.uuid4().hex}.mp3"
    output_path = output_folder / filename

    tts = gTTS(text=text, lang="en")
    tts.save(str(output_path))
    return filename
