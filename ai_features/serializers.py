
from rest_framework import serializers


class ResumeAnalysisSerializer(serializers.Serializer):

    resume = serializers.FileField()

    def validate_resume(self, value):

        # Check file extension
        if not value.name.lower().endswith(".pdf"):
            raise serializers.ValidationError(
                "Only PDF resumes are allowed."
            )

        # Check file size (maximum 5 MB)
        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "Resume size cannot exceed 5 MB."
            )

        return value
