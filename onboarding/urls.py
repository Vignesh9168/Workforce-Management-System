from django.urls import path
from .views import (TrainingMaterialView, UserTrainingProgressView, AssignTaskView, 
                    UserTasksView, CompleteTaskView, FeedbackSubmitView, 
                    MessageView, OnboardingReportView)

urlpatterns = [
    path('training/materials', TrainingMaterialView.as_view(), name='training_materials'),
    path('training/progress/<int:userId>', UserTrainingProgressView.as_view(), name='training_progress'),
    path('codebase/assign-task', AssignTaskView.as_view(), name='assign_task'),
    path('tasks/assigned/<int:userId>', UserTasksView.as_view(), name='user_tasks'),
    path('tasks/complete/<int:id>', CompleteTaskView.as_view(), name='complete_task'),
    path('feedback/submit/<int:userId>', FeedbackSubmitView.as_view(), name='submit_feedback'),
    path('messages/inbox/<int:userId>', MessageView.as_view(), name='user_messages'), # GET for inbox
    path('messages/send', MessageView.as_view(), name='send_message'), # POST for send
    path('reports/user/<int:userId>', OnboardingReportView.as_view(), name='user_report'),
]
