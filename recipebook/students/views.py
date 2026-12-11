from django.shortcuts import render, redirect
from .forms import *
from .util import *
import io
import csv
from django.http import HttpResponse
from django.db.models import Q 
from django.contrib import messages

# Student homepage
def index(request):
    return render(request, 'students/index.html')


# Import CSV page for student data
# Most of the logic below comes from a thread on Django Forums.
# Courtesy of Artur and leandrodesouzadev on Django Forums.
# Source: https://forum.djangoproject.com/t/sync-database-with-external-csv-files/17886
def import_csv(request):
    if request.method == "POST":
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            csv_file = request.FILES["csv_file"]
            
            data_set = csv_file.read().decode("UTF-8")
            io_string = io.StringIO(data_set)
            reader = csv.DictReader(io_string)

            try:
                add_student(reader)
                return redirect("students:index")
            except Exception as e:
                messages.error(request, f"Error importing CSV: {e}")
    else:
        form = CSVUploadForm()
        
    return render(request, "students/import_csv.html", {"form": form})


# Export student data to CSV
def export_student_data(request):
    response = HttpResponse(
        content_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="students.csv"'},
    )

    writer = csv.writer(response)
    writer.writerow(["student_id", "program", "academic_year", "study_hours_per_week", "attendance_percent", "assignment_score", "midterm_score",
                     "final_exam_score", "overall_score", "grade"])

    for student in Student.objects.all():
        writer.writerow([student.student_id, student.program, student.academic_year, student.study_hours_per_week, student.attendance_percent,
                         student.assignment_score, student.midterm_score, student.final_exam_score, student.overall_score, student.grade])

    return response


# Displays student records
# Uses helper method to populate filtering dropdowns dynamically
def view_student_records(request):
    students = Student.objects.all()
    context = get_dropdown_context()
    context['students'] = students
    return render(request,'students/student_records.html', context)


# Search students by ID
# Most of the necessary logic for the search feature is courtesy of Code with Stein.
# Source: https://codewithstein.com/adding-a-simple-search-30-days-of-django/
def search_students_by_id(request):
    query = request.GET.get('query', '')
    if query:
        students = Student.objects.filter(Q(student_id__icontains=query))
    else:
        students = []
    return render(request, 'students/searched_student_records.html', {'query': query, 'students': students})


# Displays student records filtered by program, academic year, and grade
def filter_students(request):
    students = get_filtered_students(request)
    students = {'students': students}
    context = get_dropdown_context()
    context.update(students)
    return render(request, 'students/filtered_student_records.html', context)


# Sort students by overall score, attendance, or study hours
def sort_students(request):
    students = get_filtered_students(request)
    #students = Student.objects.all()
    sort_by = request.POST.get('select_sort')

    if sort_by == "score":
        students = sort_students_by_score(students)
    elif sort_by == "attendance":
        students = sort_students_by_attendance(students)
    elif sort_by == "study_hours":
        students = sort_students_by_study_hours(students)

    return render(request, 'students/sorted_student_records.html', {'students': students})


# Page that displays data visualizations
# Mainly uses helper methods in the student util module
def student_stats(request):
    try:
        context = get_program_counts()
        context.update(get_academic_years(request))
        context.update(get_attendance_score_correlation())
        return render(request, 'students/student_stats.html', context)
    except Exception as e:
        messages.error(request, f"Something went wrong: {e} - Going back to homepage")
        return render(request, 'students/index.html')