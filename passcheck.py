import sys
import re

COMMON_PASSWORDS = {
    "password", "123456", "qwerty", "letmein", "admin", "welcome"
}

def check_length(password, issues):
    if len(password) < 12:
        issues.append("Password is shorter than 12 characters")
        return -15
    return 0

def check_character_variety(password, issues):
    score = 0

    if not re.search(r"[A-Z]", password):
        issues.append("Missing uppercase letter")
        score -= 10
    if not re.search(r"[a-z]", password):
        issues.append("Missing lowercase letter")
        score -= 10
    if not re.search(r"[0-9]", password):
        issues.append("Missing number")
        score -= 10
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        issues.append("Missing special character")
        score -= 10

    return score

def check_common_password(password, issues):
    if password.lower() in COMMON_PASSWORDS:
        issues.append("Password is a common password")
        return -40
    return 0

def check_sequences(password, issues):
    sequences = ["123", "abc", "qwerty"]
    for seq in sequences:
        if seq in password.lower():
            issues.append("Predictable sequence detected")
            return -15
    return 0

def check_repetition(password, issues):
    if re.search(r"(.)\1\1", password):
        issues.append("Repeated characters detected")
        return -10
    return 0

def calculate_score(password):
    score = 100
    issues = []

    score += check_length(password, issues)
    score += check_character_variety(password, issues)
    score += check_common_password(password, issues)
    score += check_sequences(password, issues)
    score += check_repetition(password, issues)

    score = max(score, 0)
    return score, issues

def risk_level(score):
    if score >= 80:
        return "Low"
    elif score >= 50:
        return "Medium"
    return "High"

def main():
    if len(sys.argv) != 2:
        print("Usage: python passcheck.py <password>")
        sys.exit(1)

    password = sys.argv[1]
    score, issues = calculate_score(password)

    print(f"Score: {score}/100")
    print(f"Risk: {risk_level(score)}")

    if issues:
        print("\nIssues:")
        for issue in issues:
            print(f"- {issue}")
    else:
        print("\nNo issues detected. Strong password!")

if __name__ == "__main__":
    main()
