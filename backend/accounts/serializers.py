from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.utils.text import slugify

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    profile_photo = serializers.ImageField(required=False, allow_null=True)
    resume = serializers.FileField(required=False, allow_null=True)
    full_name = serializers.CharField(write_only=True, required=True, allow_blank=False)
    phone = serializers.CharField(required=True, allow_blank=False)
    date_of_birth = serializers.DateField(required=False, allow_null=True)
    gender = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    address = serializers.CharField(required=False, allow_blank=True, allow_null=True)

    class Meta:
        model = User
        fields = (
            "username",
            "full_name",
            "email",
            "phone",
            "password",
            "profile_photo",
            "resume",
            "first_name",
            "last_name",
            "date_of_birth",
            "gender",
            "address",
        )
        extra_kwargs = {
            'username': {'required': False, 'allow_blank': True}
        }

    def validate_password(self, value):
        validate_password(value)
        return value

    def _ensure_username(self, email: str, maybe_username: str | None) -> str:
        base = maybe_username or (email.split("@")[0] if email else "user")
        candidate = slugify(base) or "user"
        # Ensure uniqueness by appending a counter if needed
        if not User.objects.filter(username=candidate).exists():
            return candidate
        suffix = 1
        while User.objects.filter(username=f"{candidate}{suffix}").exists():
            suffix += 1
        return f"{candidate}{suffix}"

    def create(self, validated_data):
        password = validated_data.pop("password")
        full_name = validated_data.pop("full_name", "").strip()

        # Derive first/last name from full_name when provided
        if full_name and (not validated_data.get("first_name") and not validated_data.get("last_name")):
            parts = [p for p in full_name.split(" ") if p]
            if parts:
                validated_data["first_name"] = parts[0]
                validated_data["last_name"] = " ".join(parts[1:]) if len(parts) > 1 else ""

        # Ensure username exists/unique (prefer email local-part)
        validated_data["username"] = self._ensure_username(
            validated_data.get("email", ""), validated_data.get("username")
        )

        # New users inactive until email verification completes
        user = User(is_active=False, **validated_data)
        user.set_password(password)
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "membership_id", "username", "first_name", "last_name", "email", "phone", "profile_photo", "resume", "is_email_verified", "is_active", "is_staff", "date_of_birth", "gender", "address")
        read_only_fields = ("membership_id", "is_email_verified", "is_staff", "is_active")

class AdminUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"
        read_only_fields = ("password", "last_login", "date_joined")