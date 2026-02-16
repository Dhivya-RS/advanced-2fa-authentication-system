import random
import time

otp_storage = {}

def generate_otp(username):
    otp = str(random.randint(100000, 999999))
    expiry_time = time.time() + 60  # 60 seconds validity

    otp_storage[username] = {
        "otp": otp,
        "expiry": expiry_time
    }

    return otp

def verify_otp(username, user_input_otp):
    if username not in otp_storage:
        return False, "No OTP found. Please login again."

    stored_otp = otp_storage[username]["otp"]
    expiry_time = otp_storage[username]["expiry"]

    if time.time() > expiry_time:
        del otp_storage[username]
        return False, "OTP expired."

    if user_input_otp == stored_otp:
        del otp_storage[username]
        return True, "OTP verified successfully."

    return False, "Invalid OTP."
