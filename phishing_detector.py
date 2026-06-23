import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load training data
data = pd.read_csv("phishing_training.csv")

X = data["text"]
y = data["category"]

# Convert text into numbers the model can understand
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train the AI model
model = MultinomialNB()
model.fit(X_vectorized, y)

# Common phishing indicators
urgent_words =[
    "urgent",
    "immediately",
    "final warning",
    "suspended",
    "verify now",
    "action required"]

password_words = [
    "password",
    "login",
    "sign in",
    "credentials"]

click_words = [
    "click here",
    "verify your account",
    "confirm your account",
    "reset your password"]

bank_words = [
    "bank",
    "payment",
    "credit card",
    "card details",
    "account"]

def predict_email(text):

    # Convert user input using the same vectorizer used for training
    text_vector = vectorizer.transform([text])

    prediction = model.predict(text_vector)[0]
    probabilities = model.predict_proba(text_vector)[0]

    # Highest probability becomes the confidence score
    confidence = max(probabilities) * 100

    return prediction, confidence


def analyse_risk(message):

    score = 0
    reasons = []

    # Ignore capital letters when checking keywords
    message = message.lower()

    for word in urgent_words:
        if word in message:
            score += 2
            reasons.append("Urgent language detected")
            break

    for word in password_words:
        if word in message:
            score += 3
            reasons.append("Password request detected")
            break

    for word in click_words:
        if word in message:
            score += 2
            reasons.append("Suspicious action request detected")
            break

    for word in bank_words:
        if word in message:
           score += 1
           reasons.append("Sensitive financial language detected")
           break

    # Simple link detection
    if "http://" in message or "https://" in message:
        score += 2
        reasons.append("Link detected")

    return score, reasons


print("Phishing Email Detector")
print("Type 'exit' to quit.\n")

while True:

    user_email = input("Paste email/message: ").strip()

    if user_email.lower() == "exit":
        print("Detector Closed")
        break

    prediction, confidence = predict_email(user_email)
    risk_score, reasons = analyse_risk(user_email)

    print(f"Prediction: {prediction}")
    print(f"Confidence: {confidence:.1f}%")
    print(f"Risk Score: {risk_score}/10")

    if len(reasons) > 0:
        print("Reasons:")
        for reason in reasons:
            print(f"- {reason}")
    else:
        print("Reasons: No obvious phishing warning signs found.")

    # Convert score into a final verdict
    if prediction == "phishing" and risk_score >= 5:
        verdict = "High Risk - Likely phishing attempt"

    elif prediction == "phishing" or risk_score >= 3:
        verdict = "Medium Risk - Suspicious message"

    else:
        verdict = "Low Risk - No major warning signs"

    print(f"Verdict: {verdict}")

    print()
