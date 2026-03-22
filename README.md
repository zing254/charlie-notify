# Notify Service

SMS and Email notifications for KFIE.

## Endpoints

- `POST /send-sms?to=...&message=...` — Send SMS via Africa's Talking.
- `POST /send-email?to=...&subject=...&body=...` — Send email via SMTP.
- `GET /health` — Health check.

## Environment Variables

- `AFRICAS_TALKING_API_KEY` — API key from Africa's Talking dashboard.
- `AFRICAS_TALKING_USERNAME` — AT username.
- `AFRICAS_TALKING_SENDER_ID` — Sender ID (default: KFIE)
- `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `FROM_EMAIL` — Email configuration.

## Usage

Other services call this service over HTTP. For MVP, backend can call these endpoints directly.

## Integration

Backend should trigger:
- SMS OTP to user on registration.
- SMS/email alerts for job applications, job assignment, escrow created/released, new review.
- WhatsApp later via AT's WhatsApp API (outside scope).
