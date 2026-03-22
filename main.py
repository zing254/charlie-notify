import os
import requests
import smtplib
from email.mime.text import MIMEText
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Notify Service")

# Africa's Talking config
AT_API_KEY = os.getenv("AFRICAS_TALKING_API_KEY")
AT_SENDER_ID = os.getenv("AFRICAS_TALKING_SENDER_ID", "KFIE")
AT_SMS_URL = "https://api.africastalking.com/version1/messaging"

# Email config
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
FROM_EMAIL = os.getenv("FROM_EMAIL", "noreply@kfie.com")

@app.post("/send-sms")
def send_sms(to: str, message: str):
    if not AT_API_KEY:
        # Mock for dev
        return {"status": "mocked", "to": to, "message": message}
    headers = {"ApiKey": AT_API_KEY, "Content-Type": "application/x-www-form-urlencoded"}
    data = {"username": os.getenv("AT_USERNAME"), "to": to, "message": message, "from": AT_SENDER_ID}
    resp = requests.post(AT_SMS_URL, headers=headers, data=data)
    if resp.status_code != 201:
        raise HTTPException(status_code=500, detail="SMS failed")
    return resp.json()

@app.post("/send-email")
def send_email(to: str, subject: str, body: str):
    if not all([SMTP_USER, SMTP_PASS]):
        # Mock
        return {"status": "mocked", "to": to, "subject": subject}
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL
    msg["To"] = to
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASS)
        server.send_message(msg)
    return {"status": "sent"}

@app.get("/health")
def health():
    return {"status": "ok"}
