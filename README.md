# Password Strength Checker

A secure command-line tool written in Python to evaluate password complexity, provide specific improvement feedback, and protect user input via `getpass`.

## How the Score Works
The script evaluates passwords based on multiple security criteria:
- **Length:** 12+ characters awards maximum points; under 8 characters is heavily penalized.
- **Complexity:** Checks for the inclusion of lowercase letters, uppercase letters, digits, and special characters.
- **Blacklists:** Flags passwords matching a predefined list of common weak passwords.
- **Patterns:** Detects consecutive repeated characters (e.g., `aaa`).

## How to Run
1. Ensure you have Python 3 installed.
2. Run the script from your terminal or command prompt:
   ```bash
   python password_checker.py
