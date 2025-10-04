from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.utils import timezone

from .models import ShareLink, ProfileViewLog
from .serializers import ShareLinkCreateSerializer, ShareLinkSerializer, ProfileViewLogSerializer
from profiles.serializers import ProfileSerializer

class ShareLinkViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ShareLinkSerializer

    def get_queryset(self):
        if self.request.user.is_staff:
            return ShareLink.objects.all().order_by("-created_at")
        return ShareLink.objects.filter(creator=self.request.user).order_by("-created_at")

    def get_serializer_class(self):
        if self.action == "create":
            return ShareLinkCreateSerializer
        return ShareLinkSerializer

    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)

# Public endpoint to view profile by token
@api_view(["GET"])
@permission_classes([permissions.AllowAny])
def public_profile_view(request, token):
    link = get_object_or_404(ShareLink, token=token)
    if link.is_expired():
        return Response({"detail": "Link expired."}, status=status.HTTP_410_GONE)
    if link.max_views and link.views >= link.max_views:
        return Response({"detail": "View limit reached."}, status=status.HTTP_403_FORBIDDEN)

    # Log the view
    ip = request.META.get("REMOTE_ADDR")
    ua = request.META.get("HTTP_USER_AGENT", "")
    ProfileViewLog.objects.create(share_link=link, viewer_ip=ip, viewer_user_agent=ua)
    link.views += 1
    link.save(update_fields=["views"])

    user = link.creator
    serializer = ProfileSerializer(user, context={"request": request})
    return Response(serializer.data)

# Admin endpoint to view share link logs
@api_view(["GET"])
@permission_classes([permissions.IsAdminUser])
def admin_share_logs(request, token):
    link = get_object_or_404(ShareLink, token=token)
    logs = ProfileViewLog.objects.filter(share_link=link).order_by("-viewed_at")
    serializer = ProfileViewLogSerializer(logs, many=True)
    return Response({
        "share_link": ShareLinkSerializer(link).data,
        "view_logs": serializer.data
    })