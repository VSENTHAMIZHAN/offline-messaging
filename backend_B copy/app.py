from flask import Flask, request, jsonify
from flask_cors import CORS
from crypto import generate_keys, load_keys
from db import init_db
import sqlite3, time

app = Flask(__name__)
CORS(app)  # ✅ FIX CORS

generate_keys()
PRIVATE_KEY, PUBLIC_KEY = load_keys()
init_db()

@app.route("/public-key", methods=["GET"])
def public_key():
    return jsonify({
        "public_key": PUBLIC_KEY.encode().hex()
    })

@app.route("/send", methods=["POST"])
def send():
    data = request.json

    conn = sqlite3.connect("messages.db")
    c = conn.cursor()
    c.execute(
        "INSERT INTO messages (sender, payload, ttl) VALUES (?, ?, ?)",
        (
            data.get("sender", "peer"),
            data["payload"],
            int(time.time()) + int(data["ttl"])
        )
    )
    conn.commit()
    conn.close()

    return jsonify({"status": "stored"})

@app.route("/receive", methods=["GET"])
def receive():
    now = int(time.time())

    conn = sqlite3.connect("messages.db")
    c = conn.cursor()
    c.execute(
        "SELECT id, sender, payload FROM messages WHERE ttl > ?",
        (now,)
    )
    rows = c.fetchall()

    c.execute("DELETE FROM messages WHERE ttl <= ?", (now,))
    conn.commit()
    conn.close()

    return jsonify(rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
