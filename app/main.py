from flask import Flask, jsonify

app = Flask(__name__)

@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    return response

@app.route("/")
def index():
    return jsonify({"service": "bookinfo-gateway-api", "status": "running", "version": "1.0.1"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
# Healthcheck endpoint v1.0.1
# Security headers hardening
