from fastapi import APIRouter, Request, HTTPException
from app.config import WHATSAPP_VERIFY_TOKEN
from app.agent.service import chat_with_aura
from app.agent.whatsapp import send_whatsapp_message
router = APIRouter()

@router.get("/webhook")
def verify_webhook(request: Request):

    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == WHATSAPP_VERIFY_TOKEN:
        return int(challenge)

    raise HTTPException(status_code=403, detail="Verification failed")

@router.post("/webhook")
async def receive_webhook(data: dict):

    entry = data.get("entry", [])

    if not entry:
        return {"status": "ignored"}

    changes = entry[0].get("changes", [])

    if not changes:
        return {"status": "ignored"}

    value = changes[0].get("value", {})

    messages = value.get("messages", [])

    if not messages:
        return {"status": "ignored"}

    incoming_message = messages[0]
    sender = incoming_message.get("from")
    message_type = incoming_message.get("type")

    if not sender:
        return {"status": "ignored"}

    if message_type != "text":
        return {"status": "unsupported_message_type"}

    message = incoming_message.get("text", {}).get("body", "").strip()

    if not message:
        return {"status": "ignored"}

    response = chat_with_aura(
        user_id=sender,
        message=message
    )

    print("AURA:", response)
    send_whatsapp_message(
        to=sender,
        message=response
    )
    return {"status": "processed"}