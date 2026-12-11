from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Company
from .serializers import CompanySerializer
from accounts.permissions import IsEmployer


class CompanyCreateView(generics.CreateAPIView):

    queryset = Company.objects.all()
    serializer_class = CompanySerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def perform_create(self, serializer):
        serializer.save(employer=self.request.user)   #This automatically assigns the logged-in employer as the owner of the company.

class CompanyListView(generics.ListAPIView):

    serializer_class = CompanySerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Company.objects.filter(
            employer=self.request.user
        )

class CompanyDetailView(generics.RetrieveAPIView):   #RetrieveAPIView: Retrieves one specific company.

    serializer_class = CompanySerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Company.objects.filter(
            employer=self.request.user
        )

class CompanyUpdateView(generics.UpdateAPIView):

    serializer_class = CompanySerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Company.objects.filter(
            employer=self.request.user
        )

class CompanyDeleteView(generics.DestroyAPIView):

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Company.objects.filter(
            employer=self.request.user,
            is_active=True
        )

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save(update_fields=['is_active'])