import hashlib
import json
import os

USERS_FILE = "users.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as file:
        return json.load(file)

def save_users(users):
    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)

def register_user(username, password, email):
    users = load_users()

    if username in users:
        return False, "User already exists."

    users[username] = {
        "password": hash_password(password),
        "email": email,
        "failed_attempts": 0,
        "locked": False
    }

    save_users(users)
    return True, "Registration successful!"

def login_user(username, password):
    users = load_users()

    if username not in users:
        return False, "User not found."

    if users[username]["locked"]:
        return False, "Account is locked due to multiple failed attempts."

    hashed_input = hash_password(password)

    if hashed_input == users[username]["password"]:
        users[username]["failed_attempts"] = 0
        save_users(users)
        return True, "Password verified."
    else:
        users[username]["failed_attempts"] += 1

        if users[username]["failed_attempts"] >= 3:
            users[username]["locked"] = True
            save_users(users)
            return False, "Account locked after 3 failed attempts."

        save_users(users)
        remaining = 3 - users[username]["failed_attempts"]
        return False, f"Wrong password. Attempts left: {remaining}"
