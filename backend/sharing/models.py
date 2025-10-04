import uuid
from django.db import models
from django.conf import settings
from django.utils import timezone

class ShareLink(models.Model):
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="share_links")
    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    expires_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    max_views = models.PositiveIntegerField(null=True, blank=True)  # optional
    views = models.PositiveIntegerField(default=0)

    def is_expired(self):
        return timezone.now() > self.expires_at

    def __str__(self):
        return f"{self.creator} -> {self.token}"

class ProfileViewLog(models.Model):
    share_link = models.ForeignKey(ShareLink, on_delete=models.CASCADE, related_name="view_logs")
    viewed_at = models.DateTimeField(auto_now_add=True)
    viewer_ip = models.GenericIPAddressField(null=True, blank=True)
    viewer_user_agent = models.TextField(blank=True, default="")
    viewer_email = models.EmailField(null=True, blank=True)

    def __str__(self):
        return f"View @ {self.viewed_at} for {self.share_link}"
