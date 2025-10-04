from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ShareLinkViewSet, public_profile_view, admin_share_logs

router = DefaultRouter()
router.register(r"links", ShareLinkViewSet, basename="links")

urlpatterns = [
    path("", include(router.urls)),
    # Public profile view by token (uuid)
    path("links/<uuid:token>/public/", public_profile_view, name="public-profile"),
    # Admin view logs
    path("links/<uuid:token>/logs/", admin_share_logs, name="admin-share-logs"),
]
