from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models


class User(AbstractUser):
    phone_regex = RegexValidator(
        regex=r'^05\d{8}$',
        message='رقم الجوال يجب أن يبدأ بـ 05 ويتكون من 10 أرقام.'
    )

    email = models.EmailField(
        unique=True,
        verbose_name='البريد الإلكتروني',
    )
    phone_number = models.CharField(
        max_length=10,
        unique=True,
        validators=[phone_regex],
        verbose_name='رقم الجوال',
        help_text='مثال: 05xxxxxxxx',
    )

    REQUIRED_FIELDS = ['email', 'phone_number']

    class Meta:
        verbose_name = 'مستخدم'
        verbose_name_plural = 'المستخدمون'

    def __str__(self) -> str:
        return self.username
