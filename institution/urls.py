from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import InstitutionInfoViewSet, PrincipalVicePrincipalViewSet, ManagingCommitteeMemberViewSet

router = DefaultRouter()
router.register(r'institutions', InstitutionInfoViewSet)
router.register(r'principal-vice-principal', PrincipalVicePrincipalViewSet)
router.register(r'committee-members', ManagingCommitteeMemberViewSet)

urlpatterns = [
    path('', include(router.urls)),
] 