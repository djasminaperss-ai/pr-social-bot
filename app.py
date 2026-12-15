
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>PR.SOCIAL BOT</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background: #151515;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 30px;
            }
            .card {
                background: #292929;
                padding: 25px;
                border-radius: 15px;
                margin: 20px auto;
                max-width: 350px;
            }
            h1 { color: #ff4545; }
        </style>
    </head>
    <body>
        <h1>PR.SOCIAL BOT</h1>
        <div class="card">
            <h2>Bienvenue !</h2>
            <p>Ton assistant est en ligne.</p>
            <p>Tableau de bord prêt.</p>
            <p>Connexion API à configurer.</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
