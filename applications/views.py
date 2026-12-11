from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Application
from .serializers import ApplicationSerializer,ApplicationStatusUpdateSerializer
from accounts.permissions import IsCandidate,IsEmployer
from django.shortcuts import get_object_or_404
from accounts.models import CandidateProfile
from accounts.serializers import CandidateProfileSerializer
from drf_spectacular.utils import extend_schema


@extend_schema(
    request=ApplicationSerializer
)
class ApplyForJobView(generics.CreateAPIView):

    serializer_class = ApplicationSerializer

    permission_classes = [
        IsAuthenticated,
        IsCandidate
    ]

    parser_classes = [
        MultiPartParser,
        FormParser
    ]

    def perform_create(self, serializer):
        serializer.save(candidate=self.request.user)

class CandidateApplicationListView(generics.ListAPIView):

    serializer_class = ApplicationSerializer

    permission_classes = [
        IsAuthenticated,
        IsCandidate
    ]

    def get_queryset(self):
        return Application.objects.filter(
            candidate=self.request.user
        )

class EmployerApplicationListView(generics.ListAPIView):

    serializer_class = ApplicationSerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Application.objects.filter(
            job__company__employer=self.request.user
        )

class EmployerApplicationStatusUpdateView(generics.UpdateAPIView):

    serializer_class = ApplicationStatusUpdateSerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Application.objects.filter(
            job__company__employer=self.request.user
        )

class EmployerApplicationDetailView(generics.RetrieveAPIView):

    serializer_class = ApplicationSerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Application.objects.filter(
            job__company__employer=self.request.user
        )

class EmployerCandidateProfileView(generics.RetrieveAPIView):

    serializer_class = CandidateProfileSerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_object(self):

        application = Application.objects.get(
            id=self.kwargs['pk'],
            job__company__employer=self.request.user  #This checks that the application belongs to a job owned by the logged-in employer.
        )

        return CandidateProfile.objects.get(
            user=application.candidate  #This retrieves the profile belonging to the candidate who submitted that application.
        )

class EmployerCandidateProfileView(generics.RetrieveAPIView):

    serializer_class = CandidateProfileSerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_object(self):

        application = get_object_or_404(
            Application.objects.filter(
                job__company__employer=self.request.user
            ),
            pk=self.kwargs['pk']
        )

        profile, created = CandidateProfile.objects.get_or_create(
            user=application.candidate
        )

        return profile
