from rest_framework import serializers
from .models import ShareLink, ProfileViewLog
from django.utils import timezone
from datetime import timedelta

class ShareLinkCreateSerializer(serializers.ModelSerializer):
    expiry_days = serializers.IntegerField(write_only=True, default=1)

    class Meta:
        model = ShareLink
        fields = ("id", "token", "expires_at", "created_at", "expiry_days", "max_views", "views")
        read_only_fields = ("token", "created_at", "views", "expires_at")

    def create(self, validated_data):
        days = validated_data.pop("expiry_days", 1)
        expires_at = timezone.now() + timedelta(days=days)
        link = ShareLink.objects.create(expires_at=expires_at, **validated_data)
        return link

class ShareLinkSerializer(serializers.ModelSerializer):
    creator_name = serializers.SerializerMethodField()
    
    class Meta:
        model = ShareLink
        fields = "__all__"
    
    def get_creator_name(self, obj):
        return f"{obj.creator.first_name} {obj.creator.last_name}".strip() or obj.creator.username

class ProfileViewLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfileViewLog
        fields = "__all__"
