
import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

API_URL = "https://api.pr.social/api/v1"
TOKEN = os.getenv("PR_SOCIAL_API_TOKEN")

@app.route("/")
def home():
    return "TURBOPR - Serveur en ligne !"

@app.route("/api/status")
def status():
    if not TOKEN:
        return jsonify({
            "connected": False,
            "message": "Clé API manquante"
        }), 500

    try:
        response = requests.get(
            API_URL + "/services",
            params={"api_token": TOKEN},
            timeout=20
        )
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":@app.route("/api/tasks")
def tasks():
    if not TOKEN:
        return jsonify({"error": "Clé API manquante"}), 500

    try:
        response = requests.get(
            API_URL + "/services",
            params={"api_token": TOKEN},
            timeout=20
        )
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
