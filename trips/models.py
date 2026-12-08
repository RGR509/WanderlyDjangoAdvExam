from django.db import models as m

# Create your models here.

class Trip(m.Model):
    class StatusOptions(m.TextChoices):
        PLANNED = 'Planned', 'Planned'
        ONGOING = 'Ongoing', 'Ongoing'
        COMPLETED = 'Completed', 'Completed'

    title = m.CharField(max_length=100)
    description = m.TextField()
    travelers = m.ManyToManyField('accounts.User', related_name='trips')
    destinations = m.ManyToManyField('destinations.Destination', related_name='trips')
    start_date = m.DateField()
    end_date = m.DateField()
    created_at = m.DateTimeField(auto_now_add=True)
    updated_at = m.DateTimeField(auto_now=True)
    status = m.CharField(max_length=20, choices=StatusOptions.choices, default=StatusOptions.PLANNED)
    is_public = m.BooleanField(default=False)
    budget = m.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    creator = m.ForeignKey('accounts.User', on_delete=m.CASCADE, related_name='created_trips', null=True)
