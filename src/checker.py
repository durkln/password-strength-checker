import math
import re


def estimate_entropy(password):
    pool = 0

    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(not c.isalnum() for c in password):
        pool += 32

    if pool == 0:
        return 0

    return len(password) * math.log2(pool)


def check_password(password):
    score = 0
    feedback = []

    length = len(password)

    if length >= 16:
        score += 40
    elif length >= 12:
        score += 30
    elif length >= 8:
        score += 20
    else:
        feedback.append("Password is too short")

    entropy = estimate_entropy(password)
    score += min(40, int(entropy / 2))

    if re.match(r"^(password|admin|123456)$", password.lower()):
        feedback.append("Very common password")
        score -= 30

    score = max(0, min(100, score))

    if score >= 80:
        strength = "Very Strong"
    elif score >= 60:
        strength = "Strong"
    elif score >= 40:
        strength = "Medium"
    elif score >= 20:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return {
        "score": score,
        "strength": strength,
        "entropy": round(entropy, 2),
        "feedback": feedback,
    }

