from rest_framework import serializers
from .models import Application

class ApplicationSerializer(serializers.ModelSerializer):

    resume = serializers.FileField()

    class Meta:
        model = Application
        fields = [
            'id',
            'candidate',
            'job',
            'resume',
            'status',
            'applied_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'candidate',
            'status',
            'applied_at',
            'updated_at'
        ]

    def validate_resume(self, value):

        if not value.name.lower().endswith('.pdf'):
            raise serializers.ValidationError(
                "Only PDF resumes are allowed."
            )

        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "Resume size cannot exceed 5 MB."
            )

        return value

class ApplicationStatusUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Application
        fields = ['status']