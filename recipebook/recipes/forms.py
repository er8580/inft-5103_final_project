from django import forms
from .models import Recipe, CustomRecipe, OnlineRecipe

# Custom Recipe ModelForm class
# Uses Django's built-in ModelForm class
class CustomRecipeModelForm(forms.ModelForm):
    class Meta:
        model = CustomRecipe
        fields = ['title', 'ingredients', 'instructions', 'image']

# Online Recipe ModelForm class
# Uses Django's built-in ModelForm class
class OnlineRecipeModelForm(forms.ModelForm):
    class Meta:
        model = OnlineRecipe
        fields = ['title', 'url', 'image']

# Import form
class CSVUploadForm(forms.Form):
    csv_file = forms.FileField(label="Select a CSV file")

# Recipe title search form
class SearchForm(forms.Form):
    query = forms.CharField(label = '', required=False,)