from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import FileExtensionValidator

def user_profile_photo_path(instance, filename):
    return f"user_{instance.id}/photos/{filename}"

def user_resume_path(instance, filename):
    return f"user_{instance.id}/resumes/{filename}"

class User(AbstractUser):
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    profile_photo = models.ImageField(upload_to=user_profile_photo_path, blank=True, null=True, validators=[FileExtensionValidator(["jpg", "jpeg", "png"])])
    resume = models.FileField(upload_to=user_resume_path, blank=True, null=True, validators=[FileExtensionValidator(["pdf", "doc", "docx"])])
    is_email_verified = models.BooleanField(default=False)
    membership_id = models.CharField(max_length=30, unique=True, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    REQUIRED_FIELDS = ["email"]

    def __str__(self):
        return f"{self.username} ({self.email})"