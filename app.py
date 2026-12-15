
import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

API_URL = "https://api.pr.social/api/v1"

@app.route("/")
def home():
    return """
    <h1>PR.SOCIAL BOT</h1>
    <h2>Tableau de bord</h2>
    <p>Connexion PR.SOCIAL</p>
    <a href="/services">Consulter les services</a>
    """

@app.route("/services")
def services():
    token = os.getenv("PRSOCIAL_API_TOKEN")

    if not token:
        return jsonify({"error": "Clé API manquante"}), 500

    try:
        response = requests.get(
            API_URL + "/services",
            params={"api_token": token},
            timeout=20
        )
        return jsonify(response.json()), response.status_code
    except requests.RequestException:
        return jsonify({"error": "Connexion impossible"}), 502

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
