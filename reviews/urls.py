from django.urls import path
from reviews.views import CreateReviewView, DeleteReviewView, UpdateReviewView

urlpatterns = [
    path('create/<int:destination_id>/', CreateReviewView.as_view(), name='create_review'),
    path('<int:pk>/update/', UpdateReviewView.as_view(), name='update_review'),
    path('<int:pk>/delete/', DeleteReviewView.as_view(), name='delete_review'),
]