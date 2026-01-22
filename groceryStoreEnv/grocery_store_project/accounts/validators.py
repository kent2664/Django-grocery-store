# accounts/validators.py
from django.core.exceptions import ValidationError

class ContainsNumberValidator:
    def validate(self, password, user=None):
        if not any(character.isdigit() for character in password):
            raise ValidationError(
                'at least one digit must be included in the password.',
                code='password_no_number',
            )

    def get_help_text(self):
        return 'at least one digit must be included in the password.'