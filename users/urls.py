from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import RegisterView, UserProfileView, UserMeView

urlpatterns = [
    path('user/register', RegisterView.as_view(), name='register'),
    path('user/me', UserMeView.as_view(), name='current_user'),
    path('user/login', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('user/token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('user/profile/<int:id>', UserProfileView.as_view(), name='profile'),
]
