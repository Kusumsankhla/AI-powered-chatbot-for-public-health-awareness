from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

RASA_URL = "http://localhost:5005/webhooks/rest/webhook"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=['POST'])
def chat():
    user_msg = request.json.get("message")
    response = requests.post(RASA_URL, json={"sender": "user", "message": user_msg})
    bot_responses = response.json()
    if bot_responses:
        return jsonify({"reply": bot_responses[0].get("text")})
    else:
        return jsonify({"reply": "Sorry, I did not understand."})

if __name__ == "__main__":
    # Train model if not present
    if not os.path.exists("models"):
        os.system("rasa train")
    app.run(host="0.0.0.0", port=8000, debug=True)
