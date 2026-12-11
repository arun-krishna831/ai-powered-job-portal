from django.urls import path
from .views import ResumeAnalysisView, JobMatchingView

urlpatterns = [
    path('analyze-resume/', ResumeAnalysisView.as_view(), name='analyze-resume'),

    path('match-jobs/', JobMatchingView.as_view(), name='match-jobs'),
]