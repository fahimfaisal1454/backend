from rest_framework import serializers
from .models import InstitutionInfo, PrincipalVicePrincipal, ManagingCommitteeMember

class InstitutionInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = InstitutionInfo
        fields = '__all__'

class PrincipalVicePrincipalSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrincipalVicePrincipal
        fields = '__all__'

class ManagingCommitteeMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManagingCommitteeMember
        fields = '__all__' 