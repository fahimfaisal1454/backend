from django.shortcuts import render
from rest_framework import viewsets
from .models import InstitutionInfo, PrincipalVicePrincipal, ManagingCommitteeMember
from .serializers import InstitutionInfoSerializer, PrincipalVicePrincipalSerializer, ManagingCommitteeMemberSerializer

# Create your views here.

class InstitutionInfoViewSet(viewsets.ModelViewSet):
    queryset = InstitutionInfo.objects.all()
    serializer_class = InstitutionInfoSerializer

class PrincipalVicePrincipalViewSet(viewsets.ModelViewSet):
    queryset = PrincipalVicePrincipal.objects.all()
    serializer_class = PrincipalVicePrincipalSerializer

class ManagingCommitteeMemberViewSet(viewsets.ModelViewSet):
    queryset = ManagingCommitteeMember.objects.all()
    serializer_class = ManagingCommitteeMemberSerializer
