from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate
from .permissions import IsCandidate
from .serializers import UserRegistrationSerializer,CandidateProfileSerializer
from .models import CandidateProfile


class UserRegistrationView(generics.CreateAPIView):

    serializer_class = UserRegistrationSerializer

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        user = serializer.save()

        return Response(
            {
                "message": "User registered successfully!",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "role": user.role
                }
            },
            status=status.HTTP_201_CREATED
        )


class UserLoginView(APIView):

    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user is not None:

            token, created = Token.objects.get_or_create(user=user)

            return Response(
                {
                    "message": "Login successful!",
                    "token": token.key,
                    "user": {
                        "id": user.id,
                        "username": user.username,
                        "role": user.role
                    }
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "error": "Invalid username or password"
            },
            status=status.HTTP_400_BAD_REQUEST
        )

class UserProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        return Response(
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role
            }
        )

class CandidateProfileView(generics.RetrieveUpdateAPIView):

    serializer_class = CandidateProfileSerializer

    permission_classes = [
        IsAuthenticated,
        IsCandidate
    ]

    def get_object(self):

        profile, created = CandidateProfile.objects.get_or_create(
            user=self.request.user
        )

        return profile