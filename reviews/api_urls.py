from django.urls import path
from reviews.api_views import (
    ReviewListCreateAPIView,
    ReviewDetailAPIView,
)

urlpatterns = [
    path('', ReviewListCreateAPIView.as_view(), name='api_reviews'),
    path('<int:pk>/', ReviewDetailAPIView.as_view(), name='api_review_detail'),
]