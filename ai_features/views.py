from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser

from accounts.permissions import IsCandidate

from .serializers import ResumeAnalysisSerializer
from .services import extract_text_from_pdf, analyze_resume
from .matching_service import get_matching_jobs


class ResumeAnalysisView(APIView):

    permission_classes = [IsAuthenticated, IsCandidate]

    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):

        serializer = ResumeAnalysisSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        resume_file = serializer.validated_data["resume"]

        try:
            resume_text = extract_text_from_pdf(resume_file)

            analysis = analyze_resume(resume_text)

            return Response(
                {
                    "message": "Resume analyzed successfully.",
                    "analysis": analysis
                },
                status=status.HTTP_200_OK
            )

        except ValueError as error:
            return Response(
                {"error": str(error)},
                status=status.HTTP_400_BAD_REQUEST
            )

        except Exception:
            return Response(
                {"error": "Resume analysis failed. Please try again later."},
                status=status.HTTP_502_BAD_GATEWAY
            )


class JobMatchingView(APIView):

    permission_classes = [IsAuthenticated, IsCandidate]

    def get(self, request):

        try:
            matching_jobs = get_matching_jobs(request.user)

            if matching_jobs is None:
                return Response(
                    {"error": "No uploaded resume found. Please apply for a job with your resume first."},
                    status=status.HTTP_404_NOT_FOUND
                )

            return Response(
                {
                    "message": "Job matching completed successfully.",
                    "matching_jobs": matching_jobs
                },
                status=status.HTTP_200_OK
            )

        except Exception:
            return Response(
                {"error": "Job matching failed. Please try again later."},
                status=status.HTTP_502_BAD_GATEWAY
            )