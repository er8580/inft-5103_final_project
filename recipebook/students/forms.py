from django import forms

# Import form
class CSVUploadForm(forms.Form):
    csv_file = forms.FileField(label="Select a CSV file")