from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    UserViewSet,
    RegisterViewSet,
    ProjectViewSet,
    TaskViewSet,
)

router = DefaultRouter()

# Registrar cada viewset con un basename único
router.register("users", UserViewSet, basename="users")
router.register("register", RegisterViewSet, basename="register")
router.register("projects", ProjectViewSet, basename="projects")
router.register("tasks", TaskViewSet, basename="tasks")

urlpatterns = [
    path("", include(router.urls)),
]