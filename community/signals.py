from django.db.models.signals import m2m_changed
from django.dispatch import receiver

from trips.models import Trip
from community.services import process_trip_join


@receiver(m2m_changed, sender=Trip.travelers.through)
def trip_travelers_changed(sender, instance, action, pk_set, **kwargs):

    if action == 'post_add' and pk_set:
        for user_id in pk_set:
            user = instance.travelers.get(pk=user_id)

            process_trip_join(instance, user)
