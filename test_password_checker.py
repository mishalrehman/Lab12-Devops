import unittest
from password_checker import is_strong_password

class PasswordTests(unittest.TestCase):

    def test_strong_password(self):
        self.assertTrue(is_strong_password("Secure123"))

    def test_weak_password(self):
        self.assertFalse(is_strong_password("abc"))

    def test_password_without_number(self):
        self.assertFalse(is_strong_password("password"))

if __name__ == "__main__":
    unittest.main()