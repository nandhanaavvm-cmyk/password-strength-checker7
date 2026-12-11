import getpass
import re

# List of very common passwords to check against
COMMON_PASSWORDS = [
    "password", "123456", "qwerty", "12345678", "123456789", 
    "12345", "1234", "111111", "1234567", "dragon", "baseball"
]

def check_repeated_chars(password):
    """Checks for long runs of the same character (e.g., 'aaaaaa')."""
    for i in range(len(password) - 2):
        if password[i] == password[i+1] == password[i+2]:
            return True
    return False

def evaluate_password(password):
    score = 0
    feedback = []

    # 1. Length Check
    length = len(password)
    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1
        feedback.append("Password is a bit short. Try making it at least 12 characters long.")
    else:
        feedback.append("Password is too short (less than 8 characters). Must be at least 12 characters for strong security.")

    # 2. Character Variety Checks
    has_lower = bool(re.search(r"[a-z]", password))
    has_upper = bool(re.search(r"[A-Z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_special = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

    if has_lower:
        score += 1
    else:
        feedback.append("Missing lowercase letters.")

    if has_upper:
        score += 1
    else:
        feedback.append("Missing uppercase letters.")

    if has_digit:
        score += 1
    else:
        feedback.append("Missing numbers/digits.")

    if has_special:
        score += 1
    else:
        feedback.append("Missing special characters (e.g., !, @, #, $).")

    # 3. Common Password & Repeated Character Checks
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("This is an extremely common, easily guessable password.")

    if check_repeated_chars(password):
        score = max(0, score - 1)
        feedback.append("Contains long runs of repeating characters.")

    # 4. Final Labeling
    if score >= 6 and length >= 12 and not (password.lower() in COMMON_PASSWORDS):
        label = "Strong"
    elif score >= 4:
        label = "Medium"
    else:
        label = "Weak"

    return label, feedback

def main():
    print("--- Secure Password Strength Checker ---")
    # Read password safely using getpass so it isn't shown or saved
    password = getpass.getpass("Enter a password to check: ")
    
    label, feedback = evaluate_password(password)
    
    print(f"\nStrength Rating: {label}")
    if feedback:
        print("Improvement Advice:")
        for tip in feedback:
            print(f" - {tip}")
    else:
        print("Great job! Your password meets all security criteria.")

if __name__ == "__main__":
    main()
