import os, socket, time
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify(
        message="Bonjour depuis AKS",
        pod=socket.gethostname(),
        version=os.getenv("APP_VERSION", "v1"),
    )

@app.route("/health")
def health():
    return jsonify(status="ok"), 200

@app.route("/load")
def load():
    # Consomme du CPU pendant 2 secondes : sert à tester l'autoscaling
    end = time.time() + 2
    while time.time() < end:
        sum(i * i for i in range(10000))
    return jsonify(status="charge terminée", pod=socket.gethostname())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
