
""" 
Endpoints: /health, /version, /env, /config (POST), /config/<name> (GET, DELETE)
Config values are stored in an in-memory dict (intentionally not persistent).
"""

from flask import Flask, jsonify

app = Flask(__name__)


APP_VERSION = "1.0.0"
 

@app.route("/")
def home():
    return "Hello, Flask!"


@app.get("/health")
def health():
    return jsonify(status="ok")
 
 
@app.get("/version")
def version():
    return jsonify(version=APP_VERSION)


if __name__ == "__main__":
    app.run(debug=True)
