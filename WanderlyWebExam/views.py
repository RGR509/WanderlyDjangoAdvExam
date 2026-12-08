from django.db.models import Avg
from django.views.generic import TemplateView

from destinations.models import Destination


class Home(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_destinations'] = Destination.objects.annotate(
            average_rating=Avg('reviews__rating')
            ).filter(
                average_rating__isnull=False
            ).order_by(
                '-average_rating'
            )[:3]
        return context