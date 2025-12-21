from rest_framework import generics, permissions, views, response
from .models import TrainingModule, UserTrainingProgress, OnboardingTask, FeedbackSession, Message
from .serializers import (TrainingModuleSerializer, UserTrainingProgressSerializer, 
                          OnboardingTaskSerializer, FeedbackSessionSerializer, MessageSerializer)
from django.utils import timezone
from django.contrib.auth import get_user_model

User = get_user_model()

class TrainingMaterialView(generics.ListAPIView):
    queryset = TrainingModule.objects.all()
    serializer_class = TrainingModuleSerializer
    permission_classes = (permissions.IsAuthenticated,)

class UserTrainingProgressView(generics.CreateAPIView):
    serializer_class = UserTrainingProgressSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, completion_date=timezone.now())

class AssignTaskView(generics.CreateAPIView):
    serializer_class = OnboardingTaskSerializer
    permission_classes = (permissions.IsAuthenticated,) 
    # Logic to restrict assignment to managers/HR? Assumed open for now as per minimal reqs.

class UserTasksView(generics.ListAPIView):
    serializer_class = OnboardingTaskSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return OnboardingTask.objects.filter(user=self.request.user)

class CompleteTaskView(generics.UpdateAPIView):
    queryset = OnboardingTask.objects.all()
    serializer_class = OnboardingTaskSerializer
    permission_classes = (permissions.IsAuthenticated,)
    lookup_field = 'id'

    def perform_update(self, serializer):
        serializer.save(completion_status=True, completion_date=timezone.now())

class FeedbackSubmitView(generics.CreateAPIView):
    serializer_class = FeedbackSessionSerializer
    permission_classes = (permissions.IsAuthenticated,)

class MessageView(generics.ListCreateAPIView):
    serializer_class = MessageSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Message.objects.filter(receiver=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(sender=self.request.user)

class OnboardingReportView(views.APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request, userId=None):
        if userId:
            user = User.objects.get(id=userId)
            tasks = OnboardingTask.objects.filter(user=user)
            training = UserTrainingProgress.objects.filter(user=user)
            report = {
                "user": user.username,
                "tasks_completed": tasks.filter(completion_status=True).count(),
                "total_tasks": tasks.count(),
                "training_modules_completed": training.filter(completion_status=True).count(),
                "generated_at": timezone.now()
            }
            return response.Response(report)
        return response.Response({"error": "UserId required"}, status=400)
