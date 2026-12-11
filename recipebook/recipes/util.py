from django.db import transaction
from .models import CustomRecipe, OnlineRecipe
from django.db import transaction
from .models import CustomRecipe, OnlineRecipe
from collections import Counter

# For data visualization methods
# The necessary imports for the data visualization are courtesy of DisneylandSC on Stack Overflow.
# Source: https://stackoverflow.com/questions/48286094/serving-matplotlib-graphs-with-django-without-saving
import io
import base64
import matplotlib
matplotlib.use("Agg") # Prevents opening GUI window
import matplotlib.pyplot as plt


# Helper method that creates CustomRecipe objects in database from CSV file
# Courtesy of Artur and leandrodesouzadev on Django Forums.
# Source: https://forum.djangoproject.com/t/sync-database-with-external-csv-files/17886
def add_custom_recipes(reader):
    with transaction.atomic():
        for row in reader:
            CustomRecipe.objects.create(
                    title=row["title"],
                    ingredients=row["ingredients"],
                    instructions=row["instructions"],
                    rating=int(row["rating"])
            )


# Helper method that creates OnlineRecipe objects in database from CSV file
def add_online_recipes(reader):
    with transaction.atomic():
            for row in reader:
                OnlineRecipe.objects.create(
                        title=row["title"],
                        url=row["url"],
                        rating=int(row["rating"])
                )


# Data visualization helper methods
# Render image to base64 PNG and free memory
# Most of the logic in the below method courtesy of DisneylandSC on Stack Overflow.
# Source: https://stackoverflow.com/questions/48286094/serving-matplotlib-graphs-with-django-without-saving
def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    base64_img = base64.b64encode(buf.getvalue()).decode('utf-8').replace('\n', '')
    return base64_img


# Helper method that gets count of how many recipes have each rating
def get_rating_counts(rating_list):
    rating_counts = Counter(rating_list)
    x = [1, 2, 3, 4, 5]                             # x-axis; each rating score
    y = []                                          # y-axis; how many recipes got each score
    
    for rating in x:                                # No built-in method to retrieve this value, so append to a list one-by-one
        y.append(rating_counts[rating]) 

    return x, y


# OnlineRecipe vs. CustomRecipe counts
def get_recipe_type_count_image():
    custom_count = CustomRecipe.objects.count()
    online_count = OnlineRecipe.objects.count()

    fig, ax = plt.subplots(figsize=(6, 4))
    chart = ax.bar(["Custom", "Online"], [custom_count, online_count], color="#f2cc8f")
    ax.bar_label(chart)
    ax.set_title("Count of Custom Recipes vs. Online Recipes")
    ax.set_xlabel("Types of Recipes")
    ax.set_ylabel("Number of Recipes")

    return {"recipe_count_image": fig_to_base64(fig),
            "custom_recipe_count": custom_count,
            "online_recipe_count": online_count
            }


# CustomRecipe ratings
def get_custom_recipe_rating_image():
    ratings = CustomRecipe.objects.values_list("rating", flat=True)
    x, y = get_rating_counts(ratings)

    fig, ax = plt.subplots(figsize=(6, 4))
    chart = ax.bar(x, y, color="#f2cc8f")
    ax.bar_label(chart)
    ax.set_title("Custom Recipe Rating Distribution")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of Recipes")

    return {"custom_rating_image": fig_to_base64(fig)}


# OnlineRecipe ratings
def get_online_recipe_rating_image():
    ratings = OnlineRecipe.objects.values_list("rating", flat=True)
    x, y = get_rating_counts(ratings)

    fig, ax = plt.subplots(figsize=(6, 4))
    chart = ax.bar(x, y, color="#f2cc8f")
    ax.bar_label(chart)
    ax.set_title("Online Recipe Rating Distribution")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of Recipes")

    return {"online_rating_image": fig_to_base64(fig)}