from rest_framework import serializers
from .models import TrainingModule, UserTrainingProgress, OnboardingTask, FeedbackSession, Message

class TrainingModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingModule
        fields = '__all__'

class UserTrainingProgressSerializer(serializers.ModelSerializer):
    module_name = serializers.CharField(source='module.module_name', read_only=True)
    class Meta:
        model = UserTrainingProgress
        fields = ('id', 'user', 'module', 'module_name', 'completion_status', 'completion_date')

class OnboardingTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = OnboardingTask
        fields = '__all__'

class FeedbackSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeedbackSession
        fields = '__all__'

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = '__all__'
