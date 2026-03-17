from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'phone_number', 'email', 'password1', 'password2')

    def clean_phone_number(self):
        phone_number = (self.cleaned_data.get('phone_number') or '').strip()
        if len(phone_number) != 10 or not phone_number.isdigit() or not phone_number.startswith('05'):
            raise forms.ValidationError('رقم الجوال يجب أن يبدأ بـ 05 ويتكون من 10 أرقام.')
        return phone_number
