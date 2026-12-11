from django.contrib import admin
from .models import Recipe, CustomRecipe, OnlineRecipe

# Register your models here.
admin.site.register(Recipe)
admin.site.register(CustomRecipe)
admin.site.register(OnlineRecipe)