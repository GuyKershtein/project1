import os
from flask import Flask

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "dev")

@app.route("/")
def home():
    return f"Hello from Flask! version={VERSION}\n"

@app.route("/healthz")
def health():
    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
