import os
import time
from contextlib import suppress
from pathlib import Path
from typing import Optional

from modules.twilio_api import validate_twilio_signature


def validate_request_signature(request) -> bool:
    if not request.headers.get("X-Twilio-Signature"):
        return False
    return validate_twilio_signature(request)


def cleanup_old_static_files(folder: Path, suffix: str = ".mp3", max_age_seconds: int = 300) -> None:
    if not folder.exists() or not folder.is_dir():
        return

    now = time.time()
    for file_path in folder.iterdir():
        if file_path.suffix.lower() != suffix:
            continue
        if now - file_path.stat().st_mtime > max_age_seconds:
            with suppress(OSError):
                file_path.unlink()
