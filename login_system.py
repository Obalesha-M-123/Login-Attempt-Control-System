
import os
import time
import hmac
import hashlib
import logging
from getpass import getpass

# ---------------- SECURITY SETTINGS ----------------

MAX_ATTEMPTS = 3
LOCK_DURATION = 300  # 5 minutes
PBKDF2_ITERATIONS = 600000
SALT_SIZE = 16

# ---------------- LOGGING ----------------

logging.basicConfig(
    filename="login.log",
    level=logging.INFO,
    format="%(asctime)s | Username: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# ---------------- USER DATABASE ----------------

users = {}


def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(SALT_SIZE)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS
    )

    return salt, password_hash


def register_user(username, password):
    if username in users:
        print("Username already exists.")
        return

    salt, password_hash = hash_password(password)

    users[username] = {
        "salt": salt,
        "password_hash": password_hash,
        "attempts": 0,
        "lock_until": 0
    }

    print("Registration successful!")


# ---------------- LOGIN SYSTEM ----------------

def login(username, password):

    user = users.get(username)

    if user is None:
        # Same generic response for unknown usernames.
        salt = b"\x00" * SALT_SIZE
        dummy_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            PBKDF2_ITERATIONS
        )
        hmac.compare_digest(dummy_hash, b"\x00" * len(dummy_hash))

        logging.info("%s | FAILURE", username)
        print("Invalid username or password.")
        return

    current_time = time.time()

    # Check account lock
    if current_time < user["lock_until"]:
        remaining = int(user["lock_until"] - current_time)
        minutes, seconds = divmod(remaining, 60)

        logging.info("%s | FAILURE - ACCOUNT LOCKED", username)

        print(
            f"Account locked. Try again in "
            f"{minutes} minutes and {seconds} seconds."
        )
        return

    # Verify password
    _, entered_hash = hash_password(
        password,
        user["salt"]
    )

    if hmac.compare_digest(
        entered_hash,
        user["password_hash"]
    ):
        user["attempts"] = 0
        user["lock_until"] = 0

        logging.info("%s | SUCCESS", username)
        print("Login successful! Welcome.")

    else:
        user["attempts"] += 1

        logging.info("%s | FAILURE", username)

        remaining_attempts = MAX_ATTEMPTS - user["attempts"]

        if user["attempts"] >= MAX_ATTEMPTS:
            user["lock_until"] = time.time() + LOCK_DURATION

            print("Too many wrong attempts!")
            print("Account locked for 5 minutes.")

        else:
            print("Invalid username or password.")
            print(f"Attempts remaining: {remaining_attempts}")


# ---------------- MAIN MENU ----------------

def main():

    while True:
        print("\n===== LOGIN ATTEMPT CONTROL SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            username = input("Create username: ")
            password = getpass("Create password: ")
            register_user(username, password)

        elif choice == "2":
            username = input("Username: ")
            password = getpass("Password: ")
            login(username, password)

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
