import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg["From"] = "redacted@example.com"
msg["To"] = "redacted@example.com"
msg["Subject"] = "Test"
msg.set_content("Hello world")

with smtplib.SMTP("localhost") as smtp:
    smtp.send_message(msg)
