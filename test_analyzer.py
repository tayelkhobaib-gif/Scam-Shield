from modules.message_analyzer import analyze_message

message = "Congratulations! You won a free gift. Claim now!"

result = analyze_message(message)

print("Risk Level:", result["risk_level"])
print("Warning Signs:", result["warning_signs"])