from rest_framework import serializers
from .models import User, CandidateProfile


class UserRegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'role']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role=validated_data['role']
        )
        return user


class CandidateProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = CandidateProfile
        fields = [
            'id',
            'user',
            'phone',
            'location',
            'skills',
            'experience',
            'bio',
            'resume'
        ]

        read_only_fields = ['id', 'user']

    def validate_resume(self, value):

        # Check file extension
        if not value.name.lower().endswith('.pdf'):
            raise serializers.ValidationError(
                "Only PDF resumes are allowed."
            )

        # Check file size (5 MB)
        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "Resume size cannot exceed 5 MB."
            )

        return value