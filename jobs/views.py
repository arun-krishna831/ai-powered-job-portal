from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Job
from .serializers import JobSerializer
from accounts.permissions import IsEmployer
from rest_framework.exceptions import PermissionDenied


class JobCreateView(generics.CreateAPIView):

    queryset = Job.objects.all()
    serializer_class = JobSerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def perform_create(self, serializer):
        company = serializer.validated_data['company']
        if company.employer != self.request.user:
            raise PermissionDenied(
                "You can only create jobs for your own companies."
            )
        if not company.is_active:
            raise PermissionDenied(
                "You cannot create jobs for an inactive company."
            )
        serializer.save()

class JobListView(generics.ListAPIView):

    queryset = Job.objects.filter(
        is_active=True,
        company__is_active=True
    )

    serializer_class = JobSerializer

class JobDetailView(generics.RetrieveAPIView):

    queryset = Job.objects.filter(
        is_active=True,
        company__is_active=True
    )

    serializer_class = JobSerializer

class JobUpdateView(generics.UpdateAPIView):

    serializer_class = JobSerializer

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Job.objects.filter(
            company__employer=self.request.user
        )

    def perform_update(self, serializer):

        company = serializer.validated_data.get(
            'company',
            serializer.instance.company
        )

        if company.employer != self.request.user:
            raise PermissionDenied(
                "You can only assign jobs to your own companies."
            )

        if not company.is_active:
            raise PermissionDenied(
                "You cannot assign jobs to an inactive company."
            )

        serializer.save()
    

class JobDeleteView(generics.DestroyAPIView):

    permission_classes = [
        IsAuthenticated,
        IsEmployer
    ]

    def get_queryset(self):
        return Job.objects.filter(
            company__employer=self.request.user,
            is_active=True
        )

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save(update_fields=['is_active'])