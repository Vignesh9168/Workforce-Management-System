from rest_framework import serializers
from .models import Document

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ('id', 'user', 'document_type', 'document_file', 'submission_date', 'status', 'verification_date')
        read_only_fields = ('user', 'submission_date', 'status', 'verification_date')

class DocumentVerificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ('id', 'user', 'document_type', 'status', 'verification_date')
