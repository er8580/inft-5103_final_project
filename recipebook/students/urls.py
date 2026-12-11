from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('', views.index, name='index'),
    path('import/', views.import_csv, name='import_csv'),
    path('export/', views.export_student_data, name='export_csv'),
    path('view_student_records/', views.view_student_records, name='view_student_records'),
    path('search/', views.search_students_by_id, name='search_by_id'),
    path('filtered_student_records/', views.filter_students, name='filter_students'),
    path('sorted_student_records/', views.sort_students, name='sort_students'),
    path('student_stats/', views.student_stats, name='student_stats')
]