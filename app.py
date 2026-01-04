import os
import requests
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import whisper

app = Flask(__name__)

# Load the AI model (using 'base' for speed during demo)
model = whisper.load_model("base")

@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    msg = request.form.get('Body', '').lower()
    media_url = request.form.get('MediaUrl0') # URL of the WhatsApp Voice Note
    sender_phone = request.form.get('From')
    
    resp = MessagingResponse()

    if media_url:
        # 1. Download the voice note
        audio_data = requests.get(media_url).content
        with open("complaint.ogg", "wb") as f:
            f.write(audio_data)

        # 2. AI Transcription (Supports Marathi & Hindi automatically)
        result = model.transcribe("complaint.ogg")
        transcription = result['text']

        # 3. Store in simple 'database' (for demo, just a text file)
        with open("dashboard_data.txt", "a") as db:
            db.write(f"Phone: {sender_phone} | Issue: {transcription}\n")

        resp.message(f"धन्यवाद! तुमची तक्रार नोंदवली आहे: \n\"{transcription}\"")
    else:
        resp.message("कृपया तुमची तक्रार बोलून (Voice Note) पाठवा.")

    return str(resp)

if __name__ == "__main__":
    app.run(port=5000)