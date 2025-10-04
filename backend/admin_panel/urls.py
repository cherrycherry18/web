from django.urls import path
from .views import (
    admin_login,
    admin_dashboard,
    admin_users_list,
    admin_user_detail,
    admin_user_toggle_block,
    admin_user_approve,
    admin_user_delete,
    admin_user_update,
    admin_share_links,
    admin_share_logs
)

urlpatterns = [
    path("login/", admin_login, name="admin-login"),
    path("dashboard/", admin_dashboard, name="admin-dashboard"),
    path("users/", admin_users_list, name="admin-users-list"),
    path("users/<int:user_id>/", admin_user_detail, name="admin-user-detail"),
    path("users/<int:user_id>/update/", admin_user_update, name="admin-user-update"),
    path("users/<int:user_id>/toggle-block/", admin_user_toggle_block, name="admin-user-toggle-block"),
    path("users/<int:user_id>/approve/", admin_user_approve, name="admin-user-approve"),
    path("users/<int:user_id>/delete/", admin_user_delete, name="admin-user-delete"),
    path("share/links/", admin_share_links, name="admin-share-links"),
    path("share/links/<uuid:token>/logs/", admin_share_logs, name="admin-share-logs"),
]

