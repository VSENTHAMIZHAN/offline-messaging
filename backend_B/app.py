from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3, time

app = Flask(__name__)
CORS(app)

DB = "messages.db"

def get_db():
    return sqlite3.connect(DB, check_same_thread=False)

def init_db():
    conn = get_db()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT,
            receiver TEXT,
            payload TEXT,
            expires_at INTEGER
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/send", methods=["POST"])
def send():
    data = request.json

    expires_at = int(time.time()) + int(data["ttl"])

    conn = get_db()
    c = conn.cursor()
    c.execute(
        "INSERT INTO messages (sender, receiver, payload, expires_at) VALUES (?, ?, ?, ?)",
        (data["sender"], data["receiver"], data["payload"], expires_at)
    )
    conn.commit()
    conn.close()

    return jsonify({"status": "stored"})

@app.route("/receive", methods=["GET"])
def receive():
    device = request.args.get("device")
    now = int(time.time())

    conn = get_db()
    c = conn.cursor()
    c.execute(
        "SELECT id, sender, payload, expires_at FROM messages WHERE receiver=? AND expires_at>?",
        (device, now)
    )
    rows = c.fetchall()
    conn.close()

    return jsonify(rows)

@app.route("/delete/<int:msg_id>", methods=["DELETE"])
def delete(msg_id):
    conn = get_db()
    c = conn.cursor()
    c.execute("DELETE FROM messages WHERE id=?", (msg_id,))
    conn.commit()
    conn.close()

    return jsonify({"status": "deleted"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
