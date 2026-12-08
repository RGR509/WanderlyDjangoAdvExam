from rest_framework.generics import (
    ListAPIView,
    RetrieveAPIView,
    CreateAPIView,
)
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from accounts.models import User
from accounts.serializers import PublicUserSerializer, RegisterSerializer


class UserListAPIView(ListAPIView):
    queryset = User.objects.filter(is_active=True)
    serializer_class = PublicUserSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class UserDetailAPIView(RetrieveAPIView):
    queryset = User.objects.filter(is_active=True)
    serializer_class = PublicUserSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class RegisterAPIView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]