# 🔐 Advanced Two-Factor Authentication System (Python)

## 📌 Project Overview

This project simulates a real-world secure authentication system using password hashing, account lock policies, and email-based OTP verification.

It demonstrates how modern applications implement multi-layer security to prevent unauthorized access.

---

## 🚀 Features

- Secure password hashing using SHA256
- Account lock after 3 failed login attempts
- Email-based OTP (One-Time Password) verification
- OTP expiry (60 seconds validity)
- Styled CLI user interface
- JSON-based user data storage

---

## 🛠 Technologies Used

- Python 3
- hashlib
- smtplib
- rich
- python-dotenv
- JSON

---

## ⚙️ How It Works

1. User registers with username, password, and email.
2. Password is securely hashed before storing.
3. During login:
   - Password is verified.
   - OTP is generated and sent to email.
   - OTP must be entered within 60 seconds.
4. Access is granted only after successful OTP verification.

---

## 🔒 Security Concepts Demonstrated

- Password Hashing
- Account Lock Policy
- Multi-Factor Authentication (MFA)
- Time-based OTP Validation
- Secure Credential Handling

---

## ▶️ How to Run

Install dependencies:

pip install -r requirements.txt

Run the application:

python main.py

---

## ⚠️ Note

For security reasons, the `.env` file containing email credentials is excluded using `.gitignore`.

---
---

## 📸 Screenshots

### ✅ Login Success
![Login Success](screenshots/login_success.png)

### 🔒 Account Lock After Failed Attempts
![Account Lock](screenshots/account_lock.png)

### ⏳ OTP Expired
![OTP Expired](screenshots/otp_expired.png)


## 👩‍💻 Developed By

Dhivya
