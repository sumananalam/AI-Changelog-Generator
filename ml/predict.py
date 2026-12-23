
import joblib
import re

# Load trained model
model = joblib.load("models/commit_classifier.pkl")

def predict_commit(message):
    message = message.lower()
    message = re.sub(r'[^a-zA-Z\s]', '', message)

    prediction = model.predict([message])

    probabilities = model.predict_proba([message])
    confidence = max(probabilities[0]) * 100

    print("\nCommit Message:", message)
    print("Predicted Category:", prediction[0])
    print("Confidence:", round(confidence, 2), "%")


# Test commit messages
test_messages = [
    "Added payment gateway",
    "Fixed login authentication error",
    "Improved application performance",
    "Updated installation documentation"
]

for message in test_messages:
    predict_commit(message)
