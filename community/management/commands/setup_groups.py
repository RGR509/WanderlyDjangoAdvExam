from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from destinations.models import Destination
from reviews.models import Review
from trips.models import Trip


class Command(BaseCommand):
    help = 'Create Wanderly user groups and permissions'

    def handle(self, *args, **options):

        travelers, _ = Group.objects.get_or_create(
            name='Travelers'
        )

        moderators, _ = Group.objects.get_or_create(
            name='Moderators'
        )

        # Permissions for Travelers
        traveler_models = [Destination, Review, Trip]

        traveler_permissions = []

        for model in traveler_models:
            content_type = ContentType.objects.get_for_model(model)

            permissions = Permission.objects.filter(
                content_type=content_type,
                codename__in=[
                    f'view_{model._meta.model_name}',
                ]
            )

            traveler_permissions.extend(permissions)

        traveler_permissions.extend(
            Permission.objects.filter(
                content_type=ContentType.objects.get_for_model(Trip),
                codename='add_trip'
            )
        )

        traveler_permissions.extend(
            Permission.objects.filter(
                content_type=ContentType.objects.get_for_model(Review),
                codename='add_review'
            )
        )

        travelers.permissions.set(traveler_permissions)

        # Moderators receive Traveler permissions too.
        moderator_permissions = list(traveler_permissions)

        for model in [Destination, Review]:
            content_type = ContentType.objects.get_for_model(model)

            moderator_permissions.extend(
                Permission.objects.filter(
                    content_type=content_type,
                    codename__in=[
                        f'add_{model._meta.model_name}',
                        f'change_{model._meta.model_name}',
                        f'delete_{model._meta.model_name}',
                    ]
                )
            )

        moderators.permissions.set(moderator_permissions)

        self.stdout.write(
            self.style.SUCCESS(
                'Travelers and Moderators groups created successfully.'
            )
        )
