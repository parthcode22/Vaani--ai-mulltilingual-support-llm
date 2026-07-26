from fastapi import FastAPI, Request, Query
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")

# WhatsApp calls this to verify your server
@app.get("/webhook")
def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_challenge: str = Query(None, alias="hub.challenge"),
    hub_verify_token: str = Query(None, alias="hub.verify_token")
):
    if hub_mode == "subscribe" and hub_verify_token == VERIFY_TOKEN:
        print("Webhook verified!")
        return int(hub_challenge)
    return {"error": "Invalid verify token"}

# WhatsApp sends all messages here
@app.post("/webhook")
async def receive_message(request: Request):
    data = await request.json()
    print("Incoming message:")
    print(data)
    return {"status": "ok"}