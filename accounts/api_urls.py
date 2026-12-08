from django.urls import path
from accounts.api_views import (
    UserListAPIView,
    UserDetailAPIView,
    RegisterAPIView,
)

urlpatterns = [
    path('users/', UserListAPIView.as_view(), name='api_users'),
    path('users/<int:pk>/', UserDetailAPIView.as_view(), name='api_user_detail'),
    path('register/', RegisterAPIView.as_view(), name='api_register'),
]