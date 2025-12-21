from rest_framework import generics, permissions
from .models import Document
from .serializers import DocumentSerializer, DocumentVerificationSerializer
from django.utils import timezone

class DocumentSubmissionView(generics.CreateAPIView):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        # In a real app, strict validation against userId in URL vs request user might be needed.
        # Here we assume the authenticated user is submitting for themselves or we ignore the URL param if token is present.
        # However, the requirement says POST /api/documents/submit/{userId}.
        # We can capture userId from URL, but usually token is source of truth.
        # We will use the user from the token.
        serializer.save(user=self.request.user)

class DocumentVerificationView(generics.ListAPIView):
    serializer_class = DocumentVerificationSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        # userId is in the URL, but let's restrict to the logged in user for security 
        # unless they are HR/Manager (logic omitted for brevity, assuming self-access).
        return Document.objects.filter(user=self.request.user)
