# INFT-5103 Final Project

## Application overview
This project was made using the Django web framework. Users should be able to access recipes that they have found online and custom recipes (e.g. from a physical recipe book) on this site.

## Required software
This project was developed on Windows OS using Visual Studio Code.

## Python version
3.14.0

## Dependencies
Required packages are in the requirements.txt file. See instructions below.

## Installation instructions
1.	Clone the git repository or download the ZIP file from BlackBoard.
  a.	The git repository can be cloned by running git clone https://github.com/er8580/inft5103_final_project.git in the terminal while in your desired location.
  b.	Extract the ZIP file if necessary to desired location.
2.	Navigate to the inft5103_website folder.
3.	Create a new virtual environment by running python -m venv .venv in the terminal.
4.	Run pip install -r requirements.txt to install all project requirements.

## Dataset location
The instructor-provided dataset is in the data_to_import folder.

## Execution instructions
1.  Change directories to the recipebook project by running cd recipebook in the terminal.
2.	Run the site by running python manage.py runserver in the terminal.
3.	Navigate to the site by visiting http://127.0.0.1:8000/ in your browser of choice.
  a.	Stop the server at any time by entering ctrl + c in the terminal.
4.	When finished, deactivate the virtual environment by entering deactivate in the terminal

## Major features
Users can add recipes of their choice to the database, import recipe data from a CSV file, filter/sort/search recipes via the Recipe View page, view statistics on the recipes they have in their database, and view visualizations of data trends.

## Known limitations
- The rating system for recipes is not implemented. The Recipe class has an attribute field for it, but it can only be interacted with via importing a CSV file. Additionally, this field was initially meant to only accept integer values 1-5; no limitation is currently put in place.
- Unless in the main student record view, student records cannot be sorted, filtered, or searched all at the same time.
- Error handling could be more thorough.
