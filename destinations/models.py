from django.db import models as m

# Create your models here.

class Destination(m.Model):
    class Meta:
        permissions = [
            ('can_delete_destination', 'Can delete destination'),
        ]

    class CategoryChoices(m.TextChoices):
        BEACH = "BEACH", "beach"
        LAKES = "LAKES", "lakes"
        MOUNTAIN = "MOUNTAIN", "mountain"
        FORESTS = "FORESTS", "forests"
        CAVES = "CAVES", "caves"
        MONUMENT = "MONUMENT", "monument"
        NATIONAL_PARK = "NATIONAL_PARK", "national park"
        CITY = "CITY", "city"


    class DifficultyLevel(m.TextChoices):
        EASY = "EASY", "easy"
        MEDIUM = "MEDIUM", "medium"
        HARD = "HARD", "hard"

    name = m.CharField(max_length=100)
    description = m.TextField()
    location = m.CharField(max_length=100)
    image_url = m.URLField()
    created_at = m.DateTimeField(auto_now_add=True)
    updated_at = m.DateTimeField(auto_now=True)
    difficulty_level = m.CharField(max_length=10, choices=DifficultyLevel.choices, default=DifficultyLevel.EASY)
    distance = m.FloatField()
    duration = m.FloatField()
    category = m.CharField(max_length=50, choices=CategoryChoices.choices, default='BEACH')

    def __str__(self):
        return self.name