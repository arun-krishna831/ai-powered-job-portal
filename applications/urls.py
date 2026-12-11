from django.urls import path
from .views import (
    ApplyForJobView,
    CandidateApplicationListView,
    EmployerApplicationListView,
    EmployerApplicationStatusUpdateView,
    EmployerApplicationDetailView,
    EmployerCandidateProfileView
)

urlpatterns = [
    path('apply/', ApplyForJobView.as_view(), name='apply-job'),
    path('my-applications/',CandidateApplicationListView.as_view(), name='my-applications'),
    path('received/', EmployerApplicationListView.as_view(), name='received-applications'),
    path('<int:pk>/update-status/',EmployerApplicationStatusUpdateView.as_view(), name='update-application-status'),
    path('<int:pk>/',  EmployerApplicationDetailView.as_view(),name='application-detail'),
    path('<int:pk>/candidate-profile/',EmployerCandidateProfileView.as_view(),name='employer-candidate-profile'),

]