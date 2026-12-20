
import string
import getpass

def check_password(password):

    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    print("\n--- PASSWORD SECURITY REPORT ---")
    print("Strength:", strength)
    print("Score:", str(score) + "/5")

    if suggestions:
        print("\nRecommendations:")
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("\nGreat! All password checks passed.")

print("PASSWORD STRENGTH CHECKER")
password = getpass.getpass("Enter a password to check: ")

check_password(password)
