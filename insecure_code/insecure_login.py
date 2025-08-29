
# Insecure Login System (DEMO ONLY)
import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def setup_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    c.execute("DELETE FROM users")
    c.execute("INSERT INTO users (username, password) VALUES ('admin', 'admin123!')")
    conn.commit()
    conn.close()

def login(username, password):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    print("[DEBUG] Executing:", query)
    c.execute(query)
    row = c.fetchone()
    conn.close()
    if row:
        print("Login successful (INSECURE)!")
        return True
    print("Login failed (INSECURE).")
    return False

if __name__ == "__main__":
    setup_db()
    login("admin", "admin123!")
