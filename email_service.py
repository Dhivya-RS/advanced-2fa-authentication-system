import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

def send_otp_email(to_email, otp):
    try:
        msg = MIMEText(f"Your OTP for login is: {otp}\nValid for 60 seconds.")
        msg["Subject"] = "Your 2FA OTP Code"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        return True, "OTP sent to email successfully."

    except Exception as e:
        return False, f"Error sending email: {e}"
