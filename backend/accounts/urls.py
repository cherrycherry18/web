from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterView, 
    VerifyEmailView, 
    EmailTokenObtainPairView,
    admin_dashboard,
    admin_users_list,
    admin_user_detail,
    admin_user_toggle_block,
    admin_user_approve
)

urlpatterns = [
    # Authentication endpoints
    path("register/", RegisterView.as_view(), name="register"),
    path("verify-email/<str:uidb64>/<str:token>/", VerifyEmailView.as_view(), name="verify-email"),
    path("login/", EmailTokenObtainPairView.as_view(), name="email_token_obtain_pair"),
    
    # Admin API endpoints
    path("admin/dashboard/", admin_dashboard, name="admin-dashboard"),
    path("admin/users/", admin_users_list, name="admin-users-list"),
    path("admin/users/<int:user_id>/", admin_user_detail, name="admin-user-detail"),
    path("admin/users/<int:user_id>/toggle-block/", admin_user_toggle_block, name="admin-user-toggle-block"),
    path("admin/users/<int:user_id>/approve/", admin_user_approve, name="admin-user-approve"),
]