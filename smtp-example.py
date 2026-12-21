import smtplib
from email.mime.text import MIMEText
msg = MIMEText("Hello!")
msg["Subject"] = "Test"
with smtplib.SMTP("smtp.example.com", 587) as s:
    s.starttls(); s.login("user", "pass"); s.send_message(msg)
