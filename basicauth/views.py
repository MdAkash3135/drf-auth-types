from django.shortcuts import render

# Create your views here.
# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated, IsAdminUser

class HelloBasicAuthView(APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAdminUser]

    def get(self, request):
        return Response({
            "message": f"Hello, {request.user.username}!",
            "user_id": request.user.id,
            "auth": str(request.auth),  # always None for BasicAuth
            "is_authenticated": request.user.is_authenticated
        })
