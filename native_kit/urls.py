from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet

router = DefaultRouter()
router.register(r'projects', ProjectViewSet, basename="projects")

app_name = "native_kit"
urlpatterns = [
    path('', include(router.urls))
]