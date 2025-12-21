from django.db import models
from django.conf import settings

class TrainingModule(models.Model):
    module_id = models.CharField(max_length=20, unique=True, default='T001')
    module_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.module_name

class UserTrainingProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='training_progress')
    module = models.ForeignKey(TrainingModule, on_delete=models.CASCADE)
    completion_status = models.BooleanField(default=False)
    completion_date = models.DateTimeField(null=True, blank=True)

class OnboardingTask(models.Model):
    task_id = models.CharField(max_length=20, unique=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='onboarding_tasks')
    description = models.TextField()
    completion_status = models.BooleanField(default=False)
    completion_date = models.DateTimeField(null=True, blank=True)
    feedback = models.TextField(blank=True, null=True)

class FeedbackSession(models.Model):
    feedback_id = models.CharField(max_length=20, unique=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='feedback_received')
    supervisor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='feedback_given')
    session_date = models.DateTimeField()
    feedback_text = models.TextField()

class Message(models.Model):
    message_id = models.CharField(max_length=20, unique=True)
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='received_messages')
    message_content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
