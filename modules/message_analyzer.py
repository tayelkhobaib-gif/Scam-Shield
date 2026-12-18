
def analyze_message(message):

    message = message.lower()

    suspicious_words = [
        "congratulations",
        "winner",
        "prize",
        "urgent",
        "click here",
        "claim now",
        "free gift",
        "verify your account",
        "send otp",
        "bank details",
        "limited time"
    ]

    found_words = []

    for word in suspicious_words:
        if word in message:
            found_words.append(word)

    if len(found_words) >= 3:
        risk_level = "High Risk"

    elif len(found_words) >= 1:
        risk_level = "Suspicious"

    else:
        risk_level = "No Clear Warning Signs"

    return {
        "risk_level": risk_level,
        "warning_signs": found_words
    }
