
import secrets, hashlib, hmac

PBKDF2_ITERATIONS = 150_000
SALT_BYTES = 16
MIN_PASSWORD_LEN = 8
MAX_USERNAME_LEN = 32

def make_salt():
    return secrets.token_bytes(SALT_BYTES)

def pbkdf2_hash(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, PBKDF2_ITERATIONS)

def encode_hash(salt: bytes, dk: bytes) -> str:
    return f"{PBKDF2_ITERATIONS}${salt.hex()}${dk.hex()}"

def verify_password(password: str, stored: str) -> bool:
    try:
        iterations_str, salt_hex, hash_hex = stored.split("$")
        iterations = int(iterations_str)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(hash_hex)
        dk = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, iterations)
        return hmac.compare_digest(dk, expected)
    except Exception:
        return False

def validate_username(username: str) -> bool:
    return 1 <= len(username) <= MAX_USERNAME_LEN and username.isalnum()

def validate_password(password: str) -> bool:
    return len(password) >= MIN_PASSWORD_LEN
