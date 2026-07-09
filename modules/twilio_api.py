import os
from typing import Optional
from twilio.rest import Client
from twilio.request_validator import RequestValidator

from modules.config import settings


def _get_twilio_client():
    return Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)


def initiate_outbound_call(to_phone: str, from_phone: str, webhook_url: str):
    client = _get_twilio_client()
    return client.calls.create(
        to=to_phone,
        from_=from_phone,
        url=webhook_url,
    )


def validate_twilio_signature(request) -> bool:
    validator = RequestValidator(settings.TWILIO_AUTH_TOKEN)
    signature = request.headers.get("X-Twilio-Signature", "")
    url = request.url
    params = request.form.to_dict() if request.form else request.values.to_dict()
    return validator.validate(url, params, signature)
