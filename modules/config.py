import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


def _bool_env(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.lower() in ("1", "true", "yes", "on")


def _list_env(name: str, default: str = "") -> str:
    return os.getenv(name, default)


@dataclass(frozen=True)
class Settings:
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_FROM_PHONE: str
    TWILIO_TO_PHONE: str
    CALLBACK_URL: str
    NGROK_URL: str
    OPENAI_API_KEY: str
    OPENAI_MODEL: str
    OPENAI_EMBEDDING_MODEL: str
    PINECONE_API_KEY: str
    PINECONE_ENVIRONMENT: str
    PINECONE_INDEX_NAME: str
    MONGO_URI: str
    MONGO_DB_NAME: str
    MONGO_COLLECTION: str
    CORS_ORIGINS: str
    PORT: int
    DEBUG: bool
    AUDIO_RETENTION_SECONDS: int
    SPEECH_HINTS: str
    WELCOME_MESSAGE: str
    REPROMPT_MESSAGE: str
    GOODBYE_MESSAGE: str
    EMPTY_SPEECH_FALLBACK: str
    HANDLE_SPEECH_ENDPOINT: str


settings = Settings(
    TWILIO_ACCOUNT_SID=os.getenv("TWILIO_ACCOUNT_SID", ""),
    TWILIO_AUTH_TOKEN=os.getenv("TWILIO_AUTH_TOKEN", ""),
    TWILIO_FROM_PHONE=os.getenv("TWILIO_FROM_PHONE", ""),
    TWILIO_TO_PHONE=os.getenv("TWILIO_TO_PHONE", ""),
    CALLBACK_URL=os.getenv("CALLBACK_URL", ""),
    NGROK_URL=os.getenv("NGROK_URL", ""),
    OPENAI_API_KEY=os.getenv("OPENAI_API_KEY", ""),
    OPENAI_MODEL=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
    OPENAI_EMBEDDING_MODEL=os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    PINECONE_API_KEY=os.getenv("PINECONE_API_KEY", ""),
    PINECONE_ENVIRONMENT=os.getenv("PINECONE_ENVIRONMENT", ""),
    PINECONE_INDEX_NAME=os.getenv("PINECONE_INDEX_NAME", ""),
    MONGO_URI=os.getenv("MONGO_URI", ""),
    MONGO_DB_NAME=os.getenv("MONGO_DB_NAME", "ai_calling_agent"),
    MONGO_COLLECTION=os.getenv("MONGO_COLLECTION", "conversations"),
    CORS_ORIGINS=os.getenv("CORS_ORIGINS", "*"),
    PORT=int(os.getenv("PORT", "5000")),
    DEBUG=_bool_env("DEBUG", False),
    AUDIO_RETENTION_SECONDS=int(os.getenv("AUDIO_RETENTION_SECONDS", "300")),
    SPEECH_HINTS=_list_env("SPEECH_HINTS", ""),
    WELCOME_MESSAGE=os.getenv("WELCOME_MESSAGE", "Welcome to the AI Calling Agent. Please say something after the tone."),
    REPROMPT_MESSAGE=os.getenv("REPROMPT_MESSAGE", "I didn't catch that. Please speak again."),
    GOODBYE_MESSAGE=os.getenv("GOODBYE_MESSAGE", "Thank you for calling. Goodbye."),
    EMPTY_SPEECH_FALLBACK=os.getenv("EMPTY_SPEECH_FALLBACK", "I did not receive anything. Please try again."),
    HANDLE_SPEECH_ENDPOINT=os.getenv("HANDLE_SPEECH_ENDPOINT", "/handle_speech"),
)
