import sqlite3

def init_db():
    conn = sqlite3.connect("messages.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT,
            payload TEXT,
            ttl INTEGER
        )
    """)
    conn.commit()
    conn.close()
