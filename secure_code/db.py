
import sqlite3, os
from secure_code.utils import make_salt, pbkdf2_hash, encode_hash

DB_PATH = os.path.join(os.path.dirname(__file__), "users_secure.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password_hash TEXT)")
    conn.commit()
    conn.close()

def add_user(username: str, password: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    salt = make_salt()
    dk = pbkdf2_hash(password, salt)
    stored = encode_hash(salt, dk)
    c.execute("INSERT OR REPLACE INTO users (username, password_hash) VALUES (?, ?)", (username, stored))
    conn.commit()
    conn.close()

def get_user(username: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT username, password_hash FROM users WHERE username=?", (username,))
    row = c.fetchone()
    conn.close()
    return row
