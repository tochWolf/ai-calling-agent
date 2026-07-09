import os
from typing import List, Optional
import openai

from modules.config import settings

openai.api_key = settings.OPENAI_API_KEY


def _build_system_prompt() -> str:
    return (
        "You are an AI voice assistant for a Twilio phone call. "
        "Answer clearly and keep your responses brief so the caller can continue the conversation."
    )


def generate_assistant_response(user_text: str, session_id: str) -> str:
    messages = [
        {"role": "system", "content": _build_system_prompt()},
        {"role": "user", "content": user_text},
    ]

    response = openai.ChatCompletion.create(
        model=settings.OPENAI_MODEL,
        messages=messages,
        max_tokens=256,
        temperature=0.8,
    )

    return response.choices[0].message.content.strip()

