import re
import random
import string
import os

# Common weak passwords
common_passwords = [
    "123456",
    "password",
    "123456789",
    "qwerty",
    "abc123",
    "password123",
    "admin"
]

PASSWORD_FILE = "old_passwords.txt"


def check_password_reuse(password):
    if not os.path.exists(PASSWORD_FILE):
        return False

    with open(PASSWORD_FILE, "r") as file:
        old_passwords = file.read().splitlines()

    return password in old_passwords


def save_password(password):
    try:
        with open(PASSWORD_FILE, "a") as file:
            file.write(password + "\n")
        print("Password stored successfully.")
    except Exception as e:
        print("Error saving password:", e)

def generate_strong_password(length=14):
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    return ''.join(random.choice(characters) for _ in range(length))


def check_password_strength(password):
    score = 0
    feedback = []

    # Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    # Number Check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    # Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    # Weak Password Check
    if password.lower() in common_passwords:
        score = 0
        feedback.append("This is a very common password.")

    # Reuse Check
    if check_password_reuse(password):
        feedback.append("Password already used before.")
        score -= 1

    return score, feedback


def password_rating(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def main():
    print("\n===== PASSWORD STRENGTH ANALYZER =====\n")

    password = input("Enter your password: ")

    score, feedback = check_password_strength(password)

    print("\nPassword Strength:", password_rating(score))

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print("-", item)

    if password_rating(score) != "Strong":
        print("\nSuggested Strong Password:")
        print(generate_strong_password())

    if password_rating(score) == "Strong":
        save_password(password)
        print("\nPassword saved successfully.")

    print("\nThank you for using the analyzer.")


if __name__ == "__main__":
    main()