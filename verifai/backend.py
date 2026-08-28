from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates
import os
from twilio.rest import Client
import praw  
from dotenv import load_dotenv
from services.reddit_service import reddit
from services.verifier import fact_check
load_dotenv(".env")


app = FastAPI()
print("BACKEND.PY LOADED")

# Mount static files and templates
templates = Jinja2Templates(directory="templates")




TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")  
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")  
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")  


if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN:
    twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
else:
    twilio_client = None








TRUSTED_DOMAINS = [
    'wikipedia.org', 'thehindu.com', 'timesofindia.indiatimes.com',
    'bbc.com', 'reuters.com', 'apnews.com', 'aljazeera.com',
    'theguardian.com', 'nytimes.com', 'washingtonpost.com', 'cnn.com',
    'npr.org', 'pbs.org', 'smithsonianmag.com', 'medium.com',
    'who.int', 'cdc.gov', 'nih.gov', 'fda.gov', 'ema.europa.eu',
    'thelancet.com', 'nejm.org', 'jamanetwork.com', 'bmj.com',
    'nature.com', 'sciencedirect.com', 'medicalnewstoday.com',
    'medlineplus.gov', 'mayoclinic.org', 'clevelandclinic.org'
]


SERPER_API_KEY = os.getenv("SERPER_API_KEY")  



import json
import requests

from config import SERPER_API_KEY
















# Main route
@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/check", response_class=HTMLResponse)
async def check_text(request: Request, text: str = Form(...)):
    print("===== /check CALLED =====")
    print("Received:", text)

    result = await fact_check(text)

    print("RESULT:", result)

    return templates.TemplateResponse(
        "result.html",
        {
            "request": request,
            "text": text,
            "result": {
                "label": result["assessment"],
                "confidence": result["reliability_score"] / 100,
                "reasoning": result["reasoning"],
                "sources": result["sources"]
            }
        }
    )

@app.post("/reddit", response_class=HTMLResponse)
async def reddit_verify(request: Request, post_url: str = Form(...)):

    if reddit is None:
        raise HTTPException(
            status_code=500,
            detail="Reddit API credentials are not configured."
        )

    try:
        post_id = post_url.split("/comments/")[1].split("/")[0]

        submission = reddit.submission(id=post_id)

        claim = f"{submission.title}\n\n{submission.selftext}"

        result = await fact_check(claim)

        return templates.TemplateResponse(
            "result.html",
            {
                "request": request,
                "text": claim,
                "result": {
                    "label": result["assessment"],
                    "confidence": result["reliability_score"] / 100,
                    "reasoning": result["reasoning"],
                    "sources": result["sources"]
                }
            }
        )

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error processing Reddit post: {str(e)}"
        )

# WhatsApp route
@app.get("/whatsapp", response_class=HTMLResponse)
async def whatsapp_page(request: Request):
    return templates.TemplateResponse("whatsapp.html", {"request": request})


@app.post("/whatsapp/submit", response_class=HTMLResponse)
async def whatsapp_submit(request: Request, phone_number: str = Form(...), message: str = Form(...)):
    # Format phone number for WhatsApp
    if not phone_number.startswith("whatsapp:"):
        phone_number = f"whatsapp:{phone_number}"

    # Analyze text using Mistral via Hugging Face API
    result = await fact_check(message)

    # Format the response for WhatsApp
    response_text = (
        f"Fact-Checking Analysis:\n\n"
        f"Assessment: {result['assessment']}\n"
        f"Reliability Score: {result['reliability_score']}\n"
        f"Reasoning: {result['reasoning']}\n"
        f"Sources: {', '.join(result['sources']) if result['sources'] else 'No sources found'}"
    )

    # Split the message if it exceeds 4096 characters
    message_parts = [response_text[i:i+4096] for i in range(0, len(response_text), 4096)]

    try:
        # Send each part of the message
        for part in message_parts:
            message = twilio_client.messages.create(
                from_=TWILIO_WHATSAPP_NUMBER,
                body=part,
                to=phone_number
            )
        status = "Message sent successfully!"
    except Exception as e:
        status = f"Error sending message: {str(e)}"

    return templates.TemplateResponse("whatsapp_result.html", {
        "request": request,
        "status": status,
        "result": result,
        "message": message
    })


# Twilio webhook handler
@app.post("/whatsapp")
async def whatsapp_webhook(request: Request):
    form_data = await request.form()
    body = form_data.get("Body", "")
    from_number = form_data.get("From", "")

    if not body or not from_number:
        return {"status": "error", "message": "No message received"}

    # Analyze text using Mistral via Hugging Face API
    result = await fact_check(body)

    # Format the response for WhatsApp
    message_text = (
        f"Fact-Checking Analysis:\n\n"
        f"Assessment: {result['assessment']}\n"
        f"Reliability Score: {result['reliability_score']}\n"
        f"Reasoning: {result['reasoning']}\n"
        f"Sources: {', '.join(result['sources']) if result['sources'] else 'No sources found'}"
    )

    # Split the message if it exceeds 4096 characters
    message_parts = [message_text[i:i+4096] for i in range(0, len(message_text), 4096)]

    try:
        # Send each part of the message
        for part in message_parts:
            message = twilio_client.messages.create(
                from_=TWILIO_WHATSAPP_NUMBER,
                body=part,
                to=from_number
            )
        return {"status": "success", "message_sid": message.sid}
    except Exception as e:
        return {"status": "error", "message": str(e)}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=5000)
