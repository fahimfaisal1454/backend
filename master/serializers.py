from rest_framework import serializers
from .models import ClassName, Subject, GalleryItem, Banner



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


class BannerItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banner
        fields = '__all__'

    def validate_image(self, image):
        if image.size > 1 * 1024 * 1024:
            raise serializers.ValidationError("Image must be less than 1MB.")
        return image

