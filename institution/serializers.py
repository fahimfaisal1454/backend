from rest_framework import serializers
from .models import InstitutionInfo, PrincipalVicePrincipal, ManagingCommitteeMember, Notice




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



class NoticeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notice
        fields = ['id', 'title', 'description', 'pdf_file', 'date']
