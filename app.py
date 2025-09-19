from flask import Flask, request, jsonify
import joblib
from responses import responses
from flask_cors import CORS

# Load trained model
model = joblib.load("ticket_model.pkl")

app = Flask(__name__)
CORS(app)  # allow requests from frontend

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "AI Helpdesk Assistant is running!"})

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    ticket = data.get("ticket", "")

    intent = model.predict([ticket])[0]
    response = responses.get(intent, "Sorry, I can't understand this. Can you please rephrase?")

    return jsonify({"intent": intent, "response": response})

if __name__ == "__main__":
    # ✅ Important for deployment: host=0.0.0.0 + PORT from environment
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
