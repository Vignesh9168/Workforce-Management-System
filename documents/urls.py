from django.urls import path
from .views import DocumentSubmissionView, DocumentVerificationView

urlpatterns = [
    path('documents/submit/<int:userId>', DocumentSubmissionView.as_view(), name='document_submit'),
    path('documents/verify/<int:userId>', DocumentVerificationView.as_view(), name='document_verify'),
]
