from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseNotAllowed, Http404
from django.contrib import messages
from .forms import CustomRecipeModelForm, OnlineRecipeModelForm, CSVUploadForm
from .models import Recipe, CustomRecipe, OnlineRecipe
from django.db.models import Q 
from django.db.models import Avg
import csv
from .util import *

# ------------------
# View creation
# ------------------

# Home page
def home(request):
    return render(request, 'recipes/index.html')


# Page that returns specific recipe details
def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if isinstance(recipe, CustomRecipe):
        return render(request, 'recipes/custom_recipe_detail.html', {'recipe': recipe})
    elif isinstance(recipe, OnlineRecipe):
        return render(request, 'recipes/online_recipe_detail.html', {'recipe': recipe})
    else:
        messages.error(request, "This recipe cannot be edited.")


# Page that displays all recipes
def recipes_view(request):
    recipes = Recipe.objects.all()
    return render(request, 'recipes/recipes.html', {'recipes': recipes})


# Confirms that online recipe data is valid
def post_custom_recipe(request):
    if request.method == 'POST':
        form = CustomRecipeModelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Custom recipe successfully added.')
            return redirect('recipes_view')
        else:
            return HttpResponseNotAllowed(['POST'], "Method not allowed. Please use POST to submit a recipe.")


# Confirms that online recipe data is valid
def post_online_recipe(request):
    if request.method == 'POST':
        form = OnlineRecipeModelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Online recipe successfully added.')
            return redirect('recipes_view')
        else:
            return HttpResponseNotAllowed(['POST'], "Method not allowed. Please use POST to submit a recipe.")


# Pages that displays the recipe submission forms
def submit_custom_recipe(request):
    form = CustomRecipeModelForm()
    return render(request, 'recipes/submit_custom_recipe.html', {'form': form})

def submit_online_recipe(request):
    form = OnlineRecipeModelForm()
    return render(request, 'recipes/submit_online_recipe.html', {'form': form})


# Page that displays data visualizations
def recipe_stats(request):
    total_recipes = Recipe.objects.count()
    total_average_rating = Recipe.objects.aggregate(average_rating=Avg('rating'))['average_rating']
    custom_recipe_average_rating = CustomRecipe.objects.aggregate(average_rating=Avg('rating'))['average_rating']
    online_recipe_average_rating = OnlineRecipe.objects.aggregate(average_rating=Avg('rating'))['average_rating']
    context = {'total_recipes': total_recipes,
               'total_average_rating': total_average_rating,
               'custom_recipe_average_rating': custom_recipe_average_rating,
               'online_recipe_average_rating': online_recipe_average_rating}
    context.update(get_recipe_type_count_image())
    context.update(get_custom_recipe_rating_image())
    context.update(get_online_recipe_rating_image())
    return render(request, 'recipes/recipe_stats.html', context)


# Import CSV page
# Most of the logic below comes from a thread on Django Forums.
# Courtesy of Artur and leandrodesouzadev on Django Forums.
# Source: https://forum.djangoproject.com/t/sync-database-with-external-csv-files/17886
def import_recipe(request):
    if request.method == "POST":
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            csv_file = request.FILES["csv_file"]

            try:
                data_set = csv_file.read().decode("UTF-8")
                io_string = io.StringIO(data_set)
                reader = csv.DictReader(io_string)
            except Exception as e:
                messages.error(request, f"There was an error importing the file!: {e}")

            select_value = request.POST.get('select_recipe_type')

            if select_value == 'custom':
                try:
                    add_custom_recipes(reader)
                    messages.success(request, "CSV data imported successfully.")
                    return redirect("recipes_view")
                except Exception as e:
                    messages.error(request, f"Error importing CSV: {e}")
            elif select_value == 'online':
                try:
                    add_online_recipes(reader)
                    messages.success(request, "CSV data imported successfully.")
                    return redirect("recipes_view")
                except Exception as e:
                    messages.error(request, f"Error importing CSV: {e}")
            else:
                messages.error(request, f"A recipe type could not be selected!")
    else:
        form = CSVUploadForm()
        
    return render(request, "recipes/import.html", {"form": form})


# Delete recipe
def delete_recipe(request, pk):
    if request.method == 'POST':
        recipe = get_object_or_404(Recipe, pk=pk)
        recipe.image.delete(save=False)
        recipe.delete()
        messages.success(request, "Recipe deleted.")
        return redirect("recipes_view")
    else:
        messages.error(request, "A recipe could not be deleted!")


# Edit recipe
def edit_recipe(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)

    if isinstance(recipe, CustomRecipe):
        form_class = CustomRecipeModelForm
    elif isinstance(recipe, OnlineRecipe):
        form_class = OnlineRecipeModelForm
    else:
        messages.error(request, "This recipe cannot be edited.")

    if request.method == 'POST':
        form = form_class(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            messages.success(request, "Recipe updated.")
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = form_class(instance=recipe)

    return render(request, 'recipes/edit_recipe.html', {'form': form, 'recipe': recipe})


# Search recipe titles
# Most of the necessary logic for the search feature is courtesy of Code with Stein.
# Source: https://codewithstein.com/adding-a-simple-search-30-days-of-django/
def search_recipes_by_title(request):
    query = request.GET.get('query', '')
    if query:
        recipes = Recipe.objects.filter(Q(title__icontains=query))
        messages.success(request, "Search executed.")
    else:
        recipes = []
    return render(request, 'recipes/search_recipes.html', {'query': query, 'recipes': recipes})


# Filter objects in database
# Sort all recipes by type
# Custom Recipes will be on top in the results; Online Recipes will be on the bottom
def sort_recipes(request):
    queryset = Recipe.objects.order_by('polymorphic_ctype__model')
    messages.info(request, "Recipes have been sorted.")
    return render(request, 'recipes/sort_recipes.html', {'queryset': queryset})

# Show only CustomRecipes; filter out OnlineRecipes
def display_custom_recipes(request):
    queryset = Recipe.objects.instance_of(CustomRecipe)
    messages.info(request, "Showing custom recipes.")
    return render(request, 'recipes/filtered_recipes.html', {'queryset': queryset})

# Show only OnlineRecipes; filter out CustomRecipes
def display_online_recipes(request):
    queryset = Recipe.objects.instance_of(OnlineRecipe)
    messages.info(request, "Showing online recipes.")
    return render(request, 'recipes/filtered_recipes.html', {'queryset': queryset})


# Export all recipes to CSV file
def export_recipes(request):
    response = HttpResponse(
        content_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="recipes.csv"'},
    )

    writer = csv.writer(response)
    writer.writerow(["type", "title", "rating", "ingredients", "instructions", "url"])

    for recipe in Recipe.objects.all():
        if isinstance(recipe, CustomRecipe):
            writer.writerow(["custom", recipe.title, recipe.rating, recipe.ingredients, recipe.instructions, ""])
        elif isinstance(recipe, OnlineRecipe):
            writer.writerow(["online", recipe.title, recipe.rating, "", "", recipe.url])

    return response