# Day 15 - Task 4: Return JSON Server Status

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/api/status")
def server_status():

    status_info = {
        "status": "active",
        "uptime": "24h",
        "version": 1.0
    }

    return jsonify(status_info)


if __name__ == "__main__":
    app.run(debug=True)\n