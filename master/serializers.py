from rest_framework import serializers
from .models import ClassName, Subject, GalleryItem



class ClassNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassName
        fields = '__all__'




class SubjectSerializer(serializers.ModelSerializer):
    serializers.PrimaryKeyRelatedField(queryset=ClassName.objects.all())

    class Meta:
        model = Subject
        fields = '__all__'



class GalleryItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryItem
        fields = '__all__'
