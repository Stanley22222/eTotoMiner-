from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>eTotoMiner</h1>
    <h2>Platfòm nan disponib!</h2>
    <p>Byenveni sou eTotoMiner.</p>
    """

@app.route("/api/status")
def status():
    return jsonify({
        "status": "online",
        "project": "eTotoMiner"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
