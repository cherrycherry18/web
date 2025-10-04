from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.http import JsonResponse


def root_index(_request):
    return JsonResponse({
        "message": "SOCRP API running",
        "endpoints": {
            "auth_register": "/api/auth/register/",
            "auth_login": "/api/auth/login/",
            "auth_verify": "/api/auth/verify-email/<uid>/<token>/",
            "token": "/api/token/",
            "token_refresh": "/api/token/refresh/",
            "admin_dashboard": "/admin-api/dashboard/",
            "admin_users": "/admin-api/users/",
            "admin": "/admin/",
        }
    })

urlpatterns = [
    path("", root_index),
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/profile/", include("profiles.urls")),
    path("api/share/", include("sharing.urls")),
    path("admin-api/", include("admin_panel.urls")),
    # Handle browser prefetch requests to /user
    path("user", lambda request: JsonResponse({"message": "Use /api/profile/me/ for user data"})),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
