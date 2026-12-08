from django.contrib.auth.views import LogoutView, PasswordChangeView
from django.urls import path, include
from accounts.views import *

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('profile/<int:pk>/', ProfilePageView.as_view(), name='profile'),
    path('profile/<int:pk>/edit/', EditProfileView.as_view(), name='profile_edit'),
    path('profile/<int:pk>/delete/', DeleteProfileView.as_view(), name='delete_profile'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('change_password/', CustomPasswordChangeView.as_view(), name='change_password'),
]