import os
from pathlib import Path
from flask import Flask, request, jsonify
from flask_cors import CORS
from twilio.twiml.voice_response import VoiceResponse
from modules.config import settings
from modules.twilio_api import initiate_outbound_call
from modules.chatbot import generate_assistant_response
from modules.mongodb import ConversationStore
from modules.tts import synthesize_text_to_speech
from modules.agent_tools import validate_request_signature, cleanup_old_static_files

app = Flask(__name__, static_folder="static", static_url_path="/static")
CORS(app, resources={r"/*": {"origins": settings.CORS_ORIGINS}})

conversation_store = ConversationStore()


def _build_audio_url(filename: str) -> str:
    if settings.NGROK_URL:
        base_url = settings.NGROK_URL.rstrip("/")
    else:
        base_url = request.url_root.rstrip("/")
    return f"{base_url}/static/{filename}"


def _is_termination_phrase(text: str) -> bool:
    return any(token in text.lower() for token in ["goodbye", "bye", "exit", "stop", "end call", "hang up"])


@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "service": "AI Calling Agent"})


@app.route("/make_call", methods=["POST"])
def make_call():
    payload = request.get_json(force=True, silent=True) or {}
    to_phone = payload.get("to") or settings.TWILIO_TO_PHONE
    from_phone = payload.get("from") or settings.TWILIO_FROM_PHONE
    if not to_phone or not from_phone:
        return jsonify({"error": "Missing source or destination phone number."}), 400

    call = initiate_outbound_call(to_phone=to_phone, from_phone=from_phone, webhook_url=settings.CALLBACK_URL)
    return jsonify({"sid": call.sid, "status": call.status})


@app.route("/voice", methods=["POST"])
def voice_webhook():
    if not validate_request_signature(request):
        return jsonify({"error": "Invalid Twilio signature."}), 403

    response = VoiceResponse()
    gather = response.gather(
        input="speech",
        action=settings.HANDLE_SPEECH_ENDPOINT,
        method="POST",
        speech_timeout="auto",
        hints=settings.SPEECH_HINTS,
    )
    gather.say(settings.WELCOME_MESSAGE)
    response.redirect(settings.HANDLE_SPEECH_ENDPOINT)
    return str(response), 200, {"Content-Type": "application/xml"}


@app.route("/handle_speech", methods=["POST"])
def handle_speech():
    if not validate_request_signature(request):
        return jsonify({"error": "Invalid Twilio signature."}), 403

    speech_text = request.form.get("SpeechResult", "").strip()
    call_sid = request.form.get("CallSid")
    from_number = request.form.get("From")
    to_number = request.form.get("To")

    if not speech_text:
        speech_text = settings.EMPTY_SPEECH_FALLBACK

    conversation_store.save_exchange(
        session_id=call_sid,
        user_text=speech_text,
        assistant_text=None,
        metadata={"from": from_number, "to": to_number},
    )

    assistant_text = generate_assistant_response(speech_text, session_id=call_sid)
    conversation_store.save_exchange(
        session_id=call_sid,
        user_text=speech_text,
        assistant_text=assistant_text,
        metadata={"from": from_number, "to": to_number},
    )

    audio_filename = synthesize_text_to_speech(assistant_text)
    audio_url = _build_audio_url(audio_filename)

    response = VoiceResponse()
    response.play(audio_url)

    if _is_termination_phrase(speech_text):
        response.say(settings.GOODBYE_MESSAGE)
        response.hangup()
    else:
        gather = response.gather(
            input="speech",
            action=settings.HANDLE_SPEECH_ENDPOINT,
            method="POST",
            speech_timeout="auto",
            hints=settings.SPEECH_HINTS,
        )
        gather.say(settings.REPROMPT_MESSAGE)

    cleanup_old_static_files(Path(app.static_folder), suffix=".mp3", max_age_seconds=settings.AUDIO_RETENTION_SECONDS)
    return str(response), 200, {"Content-Type": "application/xml"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=settings.PORT, debug=settings.DEBUG)
