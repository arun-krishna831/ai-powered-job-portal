from rest_framework import serializers
from .models import Company


class CompanySerializer(serializers.ModelSerializer):

    class Meta:
        model = Company

        fields = [
            'id',
            'employer',
            'name',
            'description',
            'location',
            'website',
            'is_active',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'employer',
            'is_active',
            'created_at'
        ]