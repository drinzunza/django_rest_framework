from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet

router = DefaultRouter()

# <- movies will be the url after /api
router.register(r'movies', MovieViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
