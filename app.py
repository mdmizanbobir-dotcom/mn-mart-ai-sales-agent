
import os
import requests
from flask import Flask, request

app = Flask(__name__)

VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN")
PAGE_ACCESS_TOKEN = os.environ.get("PAGE_ACCESS_TOKEN")

@app.route("/", methods=["GET"])
def home():
    return "MN Market AI Sales Agent is running!"

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge", ""), 200
    return "Verification failed", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    if data.get("object") == "page":
        for entry in data.get("entry", []):
            for event in entry.get("messaging", []):
                sender = event.get("sender", {}).get("id")
                message = event.get("message", {}).get("text")

                if sender and message:
                    reply(sender, "আসসালামু আলাইকুম! MN Market-এ আপনাকে স্বাগতম। কীভাবে সাহায্য করতে পারি?")

    return "EVENT_RECEIVED", 200

def reply(user_id, text):
    url = "https://graph.facebook.com/v25.0/me/messages"
    requests.post(
        url,
        params={"access_token": PAGE_ACCESS_TOKEN},
        json={
            "recipient": {"id": user_id},
            "message": {"text": text}
        },
        timeout=15
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
