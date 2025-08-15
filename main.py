from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

AKI_BASE = "https://srv14.akinator.com:443/ws"  # Akinator server

@app.route("/new_session")
def new_session():
    lang = request.args.get("lang", "en")
    resp = requests.get(f"{AKI_BASE}/new_session", params={
        "partner": "1",
        "player": "discord",
        "lang": lang
    })
    return jsonify(resp.json())

@app.route("/answer")
def answer():
    params = request.args.to_dict()
    resp = requests.get(f"{AKI_BASE}/answer", params=params)
    return jsonify(resp.json())

@app.route("/list")
def list_guess():
    params = request.args.to_dict()
    resp = requests.get(f"{AKI_BASE}/list", params=params)
    return jsonify(resp.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
