from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify(
        message="Hello from my mini PaaS",
        version=os.getenv("APP_VERSION", "v1"),
        pod=socket.gethostname(),
    )

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
