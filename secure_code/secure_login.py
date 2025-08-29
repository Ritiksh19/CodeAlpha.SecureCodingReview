
import argparse
from secure_code import db, utils

def login(username: str, password: str) -> bool:
    row = db.get_user(username)
    if not row:
        print("Login failed!")
        return False
    _, stored_hash = row
    if utils.verify_password(password, stored_hash):
        print("Login successful!")
        return True
    print("Login failed!")
    return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Secure Login System")
    parser.add_argument("--init", action="store_true", help="Initialize DB with demo user")
    parser.add_argument("--login", action="store_true", help="Login mode")
    parser.add_argument("--username", type=str)
    parser.add_argument("--password", type=str)
    args = parser.parse_args()

    if args.init:
        db.init_db()
        db.add_user("admin", "admin123!")
        print("DB initialized with demo user: admin / admin123!")
    elif args.login:
        if args.username and args.password:
            login(args.username, args.password)
        else:
            print("Username & password required")
    else:
        parser.print_help()
