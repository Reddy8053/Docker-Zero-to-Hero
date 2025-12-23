from datetime import datetime, timezone
from flask import Flask, jsonify, request

app = Flask(__name__)

def get_client_ip(req) -> str:
    # If behind a proxy/load balancer, the real IP is usually in X-Forwarded-For
    xff = req.headers.get("X-Forwarded-For", "")
    if xff:
        # first IP in list is the client
        return xff.split(",")[0].strip()
    return req.remote_addr or ""

@app.get("/")
def root():
    return jsonify({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "ip": get_client_ip(request)
    })

if __name__ == "__main__":
    # Listen on all interfaces inside the container
    app.run(host="0.0.0.0", port=8000)

