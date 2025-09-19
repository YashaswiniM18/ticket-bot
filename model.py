import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

# Training dataset
data = {
    "text": [
        # Password reset
        "I forgot my password, how to reset it?",
        "How do I reset my account password?",
        "Need help with password reset",
        "Password forgotten, reset required",
        "I lost my password, what to do?",

        # Login issues
        "Can't log in, password is incorrect",
        "I am unable to sign in due to wrong password",
        "Login failed, invalid password",
        "Cannot login to my account",
        "Login not working, please help",

        # Leave balance
        "How to see my leave balance?",
        "Where can I check remaining leaves?",
        "Show me my leave balance",
        "How many vacation days do I have left?",
        "Leave balance details please"
    ],
    "intent": [
        # Password reset
        "password_reset", "password_reset", "password_reset", "password_reset", "password_reset",

        # Login issues
        "login_issue", "login_issue", "login_issue", "login_issue", "login_issue",

        # Leave balance
        "leave_balance", "leave_balance", "leave_balance", "leave_balance", "leave_balance"
    ]
}


df = pd.DataFrame(data)

# Build pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression())
])

# Train
model.fit(df["text"], df["intent"])

# Save model
joblib.dump(model, "ticket_model.pkl")
print("✅ Model trained and saved as ticket_model.pkl")
