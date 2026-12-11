from django.db import models
from polymorphic.models import PolymorphicModel

# Base Recipe class
class Recipe(PolymorphicModel):
    title = models.CharField(max_length=200)
    rating = models.IntegerField(default=0, null=True)
    image = models.ImageField(upload_to='recipe_images/', blank=True, null=True)

    def __str__(self):
        return f"{self.title} {self.id}"


class CustomRecipe(Recipe):
    ingredients = models.TextField()
    instructions = models.TextField()


class OnlineRecipe(Recipe):
    url = models.CharField(max_length=2000)
