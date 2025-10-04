from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfileView, EducationViewSet, ExperienceViewSet, SkillViewSet, LanguageViewSet

router = DefaultRouter()
router.register(r"educations", EducationViewSet, basename="educations")
router.register(r"experiences", ExperienceViewSet, basename="experiences")
router.register(r"skills", SkillViewSet, basename="skills")
router.register(r"languages", LanguageViewSet, basename="languages")

urlpatterns = [
    path("me/", ProfileView.as_view(), name="profile-me"),
    path("", include(router.urls)),
]
