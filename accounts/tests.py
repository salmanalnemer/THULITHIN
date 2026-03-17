from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import User


class UserModelTests(TestCase):
    def test_valid_phone_number(self):
        user = User(username='salman', email='salman@example.com', phone_number='0512345678')
        user.full_clean()

    def test_invalid_phone_number_raises_validation_error(self):
        user = User(username='baduser', email='bad@example.com', phone_number='12345')
        with self.assertRaises(ValidationError):
            user.full_clean()
