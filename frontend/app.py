from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    try:
        res = requests.get("http://backend-service:3000")
        return jsonify({
            "frontend": "Flask running",
            "backend": res.json()
        })
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    print("Starting Flask...")
    app.run(host="0.0.0.0", port=5000)
