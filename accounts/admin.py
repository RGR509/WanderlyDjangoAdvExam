
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Travel Information", {
            "fields": (
                "pfp",
                "bio",
                "home_country",
                "travel_style",
                "date_of_birth",
                "travel_experience",
            )
        }),
    )
