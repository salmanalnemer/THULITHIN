from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User

    list_display = (
        'id',
        'username',
        'phone_number',
        'email',
        'is_staff',
        'is_active',
    )
    list_filter = (
        'is_staff',
        'is_active',
        'is_superuser',
    )
    search_fields = (
        'username',
        'phone_number',
        'email',
        'first_name',
        'last_name',
    )
    ordering = ('id',)

    fieldsets = BaseUserAdmin.fieldsets + (
        ('بيانات إضافية', {'fields': ('phone_number',)}),
    )

    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('بيانات إضافية', {'classes': ('wide',), 'fields': ('email', 'phone_number')}),
    )
