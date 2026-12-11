from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='index'),                                                         # Homepage/index.html
    path('recipes/<int:pk>/', views.recipe_detail, name='recipe_detail'),                       # Goes to a page that returns recipe details for a specific recipe primary key
    path('post-custom-recipe/', views.post_custom_recipe, name='post_custom_recipe'),           # For submitting custom recipes and saving them to the database
    path('post-online-recipe/', views.post_online_recipe, name='post_online_recipe'),           # For submitting online recipes and saving them to the database
    path('submit-custom-recipe/', views.submit_custom_recipe, name='submit_custom_recipe'),     # For entering data for custom recipes
    path('submit-online-recipe/', views.submit_online_recipe, name='submit_online_recipe'),     # For entering data for online recipes
    path('recipes/', views.recipes_view, name='recipes_view'),                                  # For displaying all recipes
    path('import/', views.import_recipe, name='import_recipe'),                                 # Import recipe page
    path('stats/', views.recipe_stats, name='recipe_stats'),                                    # Displays counts of Custom vs. Online recipes
    path('recipes/<int:pk>/delete/', views.delete_recipe, name='delete_recipe'),                # Handles recipe deletion
    path('recipes/<int:pk>/edit/', views.edit_recipe, name='edit_recipe'),                      # For editing recipes by primary key
    path('search/', views.search_recipes_by_title, name='search_recipes'),                      # Returns recipes with titles containing text entered by user
    path('sort/', views.sort_recipes, name='sort_recipes'),                                     # Sorts all recipes in database so CustomRecipes are on top
    path('custom_recipes/', views.display_custom_recipes, name='display_custom_recipes'),       # For displaying only CustomRecipes
    path('online_recipes/', views.display_online_recipes, name='display_online_recipes'),       # For displaying only OnlineRecipes
    path('export/', views.export_recipes, name='export_recipes')                                # For exporting all recipes to CSV
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)