from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("id", "membership_id", "username", "email", "is_email_verified", "is_active", "is_staff")
    search_fields = ("membership_id", "username", "email")
    readonly_fields = ("membership_id",)