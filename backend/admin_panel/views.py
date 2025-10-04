from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers
from profiles.serializers import ProfileSerializer
from accounts.serializers import AdminUserSerializer

User = get_user_model()

class AdminTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Admin login serializer that ensures only staff/superuser can login"""
    
    def validate(self, attrs):
        # Map email to username field for authentication pipeline
        email = attrs.get("username") or attrs.get("email")
        password = attrs.get("password")
        if not email or not password:
            raise serializers.ValidationError("Email and password are required.")

        # Find user by email
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            # Avoid leaking existence
            return super().validate({"username": "invalid", "password": "invalid"})

        # Use parent's flow by passing username
        attrs = {"username": user.username, "password": password}
        data = super().validate(attrs)

        # Check if user is admin
        if not (user.is_staff or user.is_superuser):
            from rest_framework.exceptions import AuthenticationFailed
            raise AuthenticationFailed("Admin access required.")

        if not user.is_active or not user.is_email_verified:
            from rest_framework.exceptions import AuthenticationFailed
            raise AuthenticationFailed("Account not verified or inactive.")

        # Enrich response body with admin flags
        data.update({
            "is_staff": user.is_staff,
            "is_superuser": user.is_superuser,
            "is_email_verified": user.is_email_verified,
            "is_active": user.is_active,
            "username": user.username,
            "email": user.email,
            "membership_id": user.membership_id,
        })
        return data

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # Add custom claims so frontend can read from access token
        token["is_staff"] = user.is_staff
        token["is_superuser"] = user.is_superuser
        token["is_email_verified"] = user.is_email_verified
        token["is_active"] = user.is_active
        token["email"] = user.email
        token["membership_id"] = user.membership_id
        return token

class AdminTokenObtainPairView(TokenObtainPairView):
    permission_classes = (permissions.AllowAny,)
    serializer_class = AdminTokenObtainPairSerializer

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def admin_login(request):
    """Admin login endpoint"""
    view = AdminTokenObtainPairView.as_view()
    return view(request._request)

@api_view(["GET"])
@permission_classes([permissions.IsAdminUser])
def admin_dashboard(request):
    """Get admin dashboard statistics"""
    total_users = User.objects.count()
    active_users = User.objects.filter(is_active=True).count()
    pending_users = User.objects.filter(is_email_verified=False).count()
    blocked_users = User.objects.filter(is_active=False).count()
    
    return Response({
        "total_users": total_users,
        "active_users": active_users,
        "pending_users": pending_users,
        "blocked_users": blocked_users
    })

@api_view(["GET"])
@permission_classes([permissions.IsAdminUser])
def admin_users_list(request):
    """Get list of all users for admin table"""
    users = User.objects.all().order_by("-id")
    user_data = []
    
    for user in users:
        status_text = []
        if user.is_email_verified:
            status_text.append("Verified")
        else:
            status_text.append("Pending")
            
        if user.is_active:
            status_text.append("Active")
        else:
            status_text.append("Blocked")
            
        user_data.append({
            "id": user.id,
            "membership_id": user.membership_id,
            "name": f"{user.first_name} {user.last_name}".strip() or user.username,
            "email": user.email,
            "status": " / ".join(status_text),
            "is_active": user.is_active,
            "is_email_verified": user.is_email_verified,
            "profile_photo": request.build_absolute_uri(user.profile_photo.url) if user.profile_photo else None,
            "resume": request.build_absolute_uri(user.resume.url) if user.resume else None,
        })
    
    return Response(user_data)

@api_view(["GET"])
@permission_classes([permissions.IsAdminUser])
def admin_user_detail(request, user_id):
    """Get full user profile for admin view"""
    user = get_object_or_404(User, pk=user_id)
    
    # Use ProfileSerializer to get full profile data
    serializer = ProfileSerializer(user, context={"request": request})
    return Response(serializer.data)

@api_view(["PATCH"])
@permission_classes([permissions.IsAdminUser])
def admin_user_toggle_block(request, user_id):
    """Toggle user active/inactive status"""
    user = get_object_or_404(User, pk=user_id)
    
    # Toggle active status
    user.is_active = not user.is_active
    user.save(update_fields=["is_active"])
    
    return Response({
        "id": user.id,
        "is_active": user.is_active,
        "message": f"User {'activated' if user.is_active else 'blocked'} successfully"
    })

@api_view(["POST"])
@permission_classes([permissions.IsAdminUser])
def admin_user_approve(request, user_id):
    """Approve user (activate and verify email)"""
    user = get_object_or_404(User, pk=user_id)
    
    user.is_active = True
    user.is_email_verified = True
    user.save(update_fields=["is_active", "is_email_verified"])
    
    return Response({
        "id": user.id,
        "is_active": user.is_active,
        "is_email_verified": user.is_email_verified,
        "message": "User approved successfully"
    })

@api_view(["DELETE"])
@permission_classes([permissions.IsAdminUser])
def admin_user_delete(request, user_id):
    """Delete user permanently"""
    user = get_object_or_404(User, pk=user_id)
    
    # Prevent admin from deleting themselves
    if user == request.user:
        return Response({
            "error": "You cannot delete your own account"
        }, status=status.HTTP_400_BAD_REQUEST)
    
    user_email = user.email
    user.delete()
    
    return Response({
        "message": f"User {user_email} deleted successfully"
    })

@api_view(["PATCH"])
@permission_classes([permissions.IsAdminUser])
def admin_user_update(request, user_id):
    """Update user profile (admin can override any field)"""
    user = get_object_or_404(User, pk=user_id)
    
    # Allow admin to update any field
    serializer = AdminUserSerializer(user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({
            "id": user.id,
            "message": "User profile updated successfully",
            "data": serializer.data
        })
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
@permission_classes([permissions.IsAdminUser])
def admin_share_links(request):
    """Get all share links for admin view"""
    from sharing.models import ShareLink
    from sharing.serializers import ShareLinkSerializer
    
    links = ShareLink.objects.all().order_by("-created_at")
    serializer = ShareLinkSerializer(links, many=True, context={"request": request})
    return Response(serializer.data)

@api_view(["GET"])
@permission_classes([permissions.IsAdminUser])
def admin_share_logs(request, token):
    """Get view logs for a specific share link"""
    from sharing.models import ShareLink, ProfileViewLog
    from sharing.serializers import ShareLinkSerializer, ProfileViewLogSerializer
    
    link = get_object_or_404(ShareLink, token=token)
    logs = ProfileViewLog.objects.filter(share_link=link).order_by("-viewed_at")
    
    return Response({
        "share_link": ShareLinkSerializer(link, context={"request": request}).data,
        "view_logs": ProfileViewLogSerializer(logs, many=True).data
    })