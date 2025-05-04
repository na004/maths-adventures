import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mathsadventures.settings")
import django
django.setup()

import unittest
from schooladmin.views import generate_password
from adaptivequestions.views import validate_answer

class TestGeneratePassword(unittest.TestCase):
    def test_password_length(self):
        for i in range(10):
            password = generate_password()
            self.assertGreaterEqual(len(password), 8, "Password should be at least 8 characters long")

    def test_password_not_numeric(self):
        for i in range(10):
            password = generate_password()
            self.assertFalse(password.isnumeric(), "Password should not be entirely numeric")

    def test_password_has_uppercase(self):
        for i in range(10):
            password = generate_password()
            self.assertTrue(any(c.isupper() for c in password), "Password should contain at least one uppercase letter")

    def test_password_has_lowercase(self):
        for i in range(10):
            password = generate_password()
            self.assertTrue(any(c.islower() for c in password), "Password should contain at least one lowercase letter")

    def test_password_has_digit(self):
        for i in range(10):
            password = generate_password()
            self.assertTrue(any(c.isdigit() for c in password), "Password should contain at least one digit")

    def test_password_has_symbol(self):
        special_chars = set('!@#$%^&*()')
        for i in range(10):
            password = generate_password()
            self.assertTrue(any(c in special_chars for c in password), "Password should contain at least one special character")

class TestValidateAnswer(unittest.TestCase):
    def test_exact_numbers(self):
        self.assertTrue(validate_answer("3", 3))
        self.assertTrue(validate_answer("4.0", "4"))
        self.assertTrue(validate_answer(" 5.000 ", "5"))
        self.assertTrue(validate_answer("0.00", 0))
        self.assertTrue(validate_answer("100.0", 100))

    def test_inexact_numbers(self):
        self.assertFalse(validate_answer("3.14", "3.1415"))
        self.assertFalse(validate_answer("2.5000001", "2.50"))

    def test_fractions_equal(self):
        self.assertTrue(validate_answer("1/2", 0.5))
        self.assertTrue(validate_answer("2/4", "0.5"))
        self.assertTrue(validate_answer(" 3 / 6 ", "0.5"))
        self.assertTrue(validate_answer("4/14", "2/7"))
        self.assertTrue(validate_answer("0/10", "0"))

    def test_fractions_not_equal(self):
        self.assertFalse(validate_answer("1/2", "0.6"))
        self.assertFalse(validate_answer("3/4", "0.5"))

    def test_fallback_to_string(self):
        self.assertTrue(validate_answer("apple", "  APPLE "))
        self.assertFalse(validate_answer("apple", "banana"))

    def test_mixed_strings_and_numbers(self):
        self.assertFalse(validate_answer("5a", "5"))
        self.assertTrue(validate_answer("abc123", "  ABC123 "))


if __name__ == '__main__':
    unittest.main()
