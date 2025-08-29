
import unittest
from secure_code import db, secure_login

class TestSecureLogin(unittest.TestCase):
    def setUp(self):
        db.init_db()
        db.add_user("testuser", "StrongPass123")

    def test_success(self):
        self.assertTrue(secure_login.login("testuser", "StrongPass123"))

    def test_fail_password(self):
        self.assertFalse(secure_login.login("testuser", "WrongPass"))

    def test_fail_user(self):
        self.assertFalse(secure_login.login("nouser", "any"))

if __name__ == "__main__":
    unittest.main()
