from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView

from reviews.forms import ReviewForm
from reviews.models import Review


# Create your views here.

class CreateReviewView(CreateView):
    model = Review
    form_class = ReviewForm

    def form_valid(self, form):
        review = form.save(commit=False)
        review.user = self.request.user
        review.destination_id = self.kwargs['destination_id']
        review.save()
        return redirect('destination_details', pk=review.destination.pk)

class ReviewOwnerOrModeratorMixin(
    LoginRequiredMixin,
    UserPassesTestMixin
):
    def test_func(self):
        review = self.get_object()
        user = self.request.user

        return (
            review.user_id == user.pk
            or user.has_perm('destinations.can_delete_destination')
        )

    raise_exception = True


class UpdateReviewView(
    ReviewOwnerOrModeratorMixin,
    UpdateView
):
    template_name = 'destinations/update_review.html'
    model = Review
    form_class = ReviewForm
    context_object_name = 'review'
    success_url = reverse_lazy('destinations')


class DeleteReviewView(
    ReviewOwnerOrModeratorMixin,
    DeleteView
):
    template_name = 'destinations/delete_review.html'
    model = Review
    context_object_name = 'review'
    success_url = reverse_lazy('destinations')