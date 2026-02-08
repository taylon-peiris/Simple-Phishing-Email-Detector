found_words = []
score = 0

phishing_keywords = [
    "urgent", "immediate action", "act now", "last warning",
    "account suspended", "security alert", "verify", "confirm",
    "login", "sign in", "password", "reset password",
    "payment failed", "unusual activity", "refund",
    "click here", "open attachment", "download",
    "you won", "congratulations", "free gift",
    "paypal", "google", "microsoft", "apple", "amazon"
]

email = input("Paste the Email content here: ").lower()

for word in phishing_keywords:
    if word in email:
        score = score + 1
        found_words.append(word)
        

if score == 0:
    print("--Low Risk, no any common phishing keywords found--")
elif score <= 2:
    print("---Medium Risk, some common phishing keywords found.---")
else:
    print("***High Risk, many common phising keywords found.***")
    
print()
print("Phishing Keywords Found,")
if found_words:
    for word in found_words:
        print(f" - {word}")
else:
    print("-None-")
    
    