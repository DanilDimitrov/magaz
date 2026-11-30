# from rest_framework import serializers

# class CourseSerializer(serializers.Serializer):
#     title = serializers.CharField(max_length=200)
#     description = serializers.CharField()
#     start_date = serializers.DateField()

#     def create(self, validated_data):
#         return Course.objects.create(**validated_data)

#     def update(self, instance, validated_data):
#         instance.title = validated_data.get('title', instance.title)
#         instance.description = validated_data.get('description', instance.description)
#         instance.save()
#         return instance

from rest_framework import serializers
from .models import Article

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = "__all__"

    def validate_title(self, value):
        if 'django' not in value.lower():
            raise serializers.ValidationError("Назва поста повинна містити слово 'Django'")
        return value

