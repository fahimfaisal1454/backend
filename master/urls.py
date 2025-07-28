# school/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClassNameViewSet, SubjectViewSet, GalleryItemViewSet

router = DefaultRouter()
router.register('classes', ClassNameViewSet)
router.register('subjects', SubjectViewSet)
router.register('gallery', GalleryItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
